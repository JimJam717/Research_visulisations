"""Check the static site and paper records with Python 3.10+ (standard library)."""

import argparse
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / 'work/_index.md'
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\((?:<([^>\n]+)>|([^\s)]+))\)')
REVIEW_HASH = re.compile(r'^- (PDF|Deliverable|Evidence) SHA-256 · `([0-9a-fA-F]{64})`$', re.M)


class HtmlPage(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = Counter()
        self.links = []
        self.findings = set()
        self.feed(path.read_text(encoding='utf-8-sig'))

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get('id'):
            self.ids[attrs['id']] += 1
        if attrs.get('data-finding'):
            self.findings.add(attrs['data-finding'])
        self.links.extend((self.getpos()[0], attrs[key]) for key in ('href', 'src') if attrs.get(key))


def local_target(origin, link):
    url = urlsplit(link)
    if url.scheme == 'file':
        raise ValueError('machine-local file URL')
    if url.scheme or url.netloc:
        return None, ''
    path = unquote(url.path)
    if path.startswith('/') or '\\' in path:
        raise ValueError('use a relative URL with forward slashes')
    target = origin
    if path:
        target = origin.parent
        for part in path.split('/'):
            if part == '..':
                target = target.parent
                if not target.is_relative_to(ROOT):
                    raise ValueError('path leaves the repository')
            elif part and part != '.':
                if not target.is_dir() or part not in {entry.name for entry in target.iterdir()}:
                    raise ValueError(f'missing path or incorrect case at {part!r}')
                target /= part
        if not target.resolve().is_relative_to(ROOT):
            raise ValueError('path leaves the repository')
    return target, unquote(url.fragment)


def record_link(readme, body, label):
    line = re.search(rf'^- \*\*{label}\*\* · (.*)$', body, re.M)
    link = LINK.search(line[1]) if line else None
    if not link:
        raise ValueError(f'missing {label} link')
    target, _ = local_target(readme, link[1] or link[2])
    if not target or not target.is_file():
        raise ValueError(f'{label} must link to a local file')
    return target


def fingerprints(pdf_hash, deliverable, evidence):
    # Normalize text line endings so the same checkout can be reviewed on Windows and Linux.
    return {
        'PDF': pdf_hash,
        'Deliverable': sha256(deliverable.read_bytes().replace(b'\r\n', b'\n')).hexdigest(),
        'Evidence': sha256(evidence.read_bytes().replace(b'\r\n', b'\n')).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument('--write-index', action='store_true', help='refresh the internal paper index')
    action.add_argument('--fingerprints', metavar='PAPER_ID', help='print the hashes for a new review record')
    args = parser.parse_args()

    hubs = [ROOT / name for name in ('index.html', 'yannick.html', 'alessio.html')]
    explainers = set(ROOT.glob('outputs/*/index.html')) | set(ROOT.glob('outputs_allesio/*.html'))
    docs = [ROOT / 'README.md', ROOT / 'AGENTS.md']
    errors = []
    page_counts = {}
    registered = set()
    rows = []
    records = sorted((ROOT / 'work').glob('*/README.md'))
    if args.fingerprints:
        records = [path for path in records if path.parent.name == args.fingerprints]
        if not records:
            parser.error(f'no paper record for {args.fingerprints}')

    for readme in records:
        folder = readme.parent
        evidence = folder / 'evidence.md'
        review = folder / 'check.md'
        try:
            body = readme.read_text(encoding='utf-8-sig')
            title = re.search(r'^# (.+)$', body, re.M)
            if not title or not evidence.is_file():
                raise ValueError('record needs a first-level heading and evidence.md')
            pdf = record_link(readme, body, 'Source version')
            if pdf.suffix.lower() != '.pdf' or not pdf.is_relative_to(ROOT / 'papers/inbox'):
                raise ValueError('source must be a PDF in papers/inbox')
            expected = re.search(r'SHA-256 `([0-9a-fA-F]{64})`', body)
            pdf_hash = sha256(pdf.read_bytes()).hexdigest()
            if not expected or expected[1].lower() != pdf_hash:
                raise ValueError('registered source SHA-256 does not match the PDF')
            count = re.search(r'\b([1-9][0-9]*) (?:PDF )?pages\.', body)
            if count:
                page_counts[pdf] = int(count[1])
            docs.extend((readme, evidence))
            if re.search(r'^- \*\*Deliverable\*\* · Pending\.$', body, re.M):
                if args.fingerprints or review.is_file():
                    raise ValueError('a review needs a deliverable')
                rows.append(f'- [{title[1]}]({folder.name}/README.md) · Deliverable pending')
                continue
            deliverable = record_link(readme, body, 'Deliverable')
            if args.fingerprints:
                for label, digest in fingerprints(pdf_hash, deliverable, evidence).items():
                    print(f'- {label} SHA-256 · `{digest}`')
                return 0
            if deliverable.suffix.lower() == '.html':
                explainers.add(deliverable)
            registered.add(deliverable)
            detail = 'Review notes in the paper record'
            if review.is_file():
                docs.append(review)
                hashes = fingerprints(pdf_hash, deliverable, evidence)
                recorded = REVIEW_HASH.findall(review.read_text(encoding='utf-8-sig'))
                if len(recorded) != len(hashes) or {label: value.lower() for label, value in recorded} != hashes:
                    errors.append(f'{review.relative_to(ROOT)}: missing or stale review fingerprints')
                detail = f'[Scoped review]({folder.name}/check.md)'
            rows.append(f'- [{title[1]}]({folder.name}/README.md) · {detail}')
        except (OSError, ValueError) as error:
            errors.append(f'{readme.relative_to(ROOT)}: {error}')

    html = {}
    for path in sorted(set(hubs) | explainers):
        try:
            page = html[path] = HtmlPage(path)
            for ident, count in page.ids.items():
                if count > 1:
                    errors.append(f'{path.relative_to(ROOT)}: duplicate HTML ID {ident!r}')
            for ident in sorted(page.findings - page.ids.keys()):
                errors.append(f'{path.relative_to(ROOT)}: Explore finding {ident!r} has no static HTML ID')
        except (OSError, ValueError) as error:
            errors.append(f'{path.relative_to(ROOT)}: {error}')

    def check_link(path, line, link):
        try:
            target, fragment = local_target(path, link)
            if target and path in html and target.is_dir():
                target = local_target(target / '_', 'index.html')[0]
            if target in html and fragment and fragment not in html[target].ids:
                raise ValueError(f'missing HTML ID {fragment!r}')
            if target and target.suffix.lower() == '.pdf' and fragment.startswith('page='):
                if not re.fullmatch(r'page=[1-9][0-9]*', fragment):
                    raise ValueError('PDF page must be a positive integer')
                if target in page_counts and int(fragment[5:]) > page_counts[target]:
                    raise ValueError(f'PDF page exceeds registered page count ({page_counts[target]})')
        except ValueError as error:
            errors.append(f'{path.relative_to(ROOT)}:{line}: {link!r}: {error}')

    for path, page in html.items():
        for line, link in page.links:
            check_link(path, line, link)
    for path in docs:
        for line, content in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
            for match in LINK.finditer(content):
                check_link(path, line, match[1] or match[2])

    if not errors:
        lines = ['<!-- Generated by _tools/check_project.py --write-index. -->', '', '# Paper records', '', *rows]
        unregistered = sorted(explainers - registered)
        if unregistered:
            lines.extend(('', '## Existing explainers awaiting a paper record', ''))
            for path in unregistered:
                label = path.stem if path.stem != 'index' else path.parent.name
                lines.append(f'- [{label}](../{quote(path.relative_to(ROOT).as_posix())})')
        index = '\n'.join(lines) + '\n'
        if args.write_index:
            INDEX.write_text(index, encoding='utf-8')
        elif not INDEX.is_file() or INDEX.read_text(encoding='utf-8') != index:
            errors.append('work/_index.md: run python -I _tools/check_project.py --write-index')

    for error in errors:
        print(error)
    if errors:
        return 1
    print(f'Passed static checks for {len(explainers)} explainers, {len(hubs)} hubs and {len(records)} paper records.')
    return 0


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    raise SystemExit(main())
