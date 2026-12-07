(() => {
  const read = document.querySelector('#read');
  const records = document.querySelector('#records');
  const articles = [...records.children];
  const items = new Map(articles.map(article => [article.id, article]));
  const explore = document.querySelector('#explore');
  const template = document.querySelector('#explore-template');

  explore.append(template.content.cloneNode(true));
  const topics = explore.querySelector('#topic-buttons');
  const pathTitle = explore.querySelector('#path-title');
  const pathYears = explore.querySelector('#path-years');
  const pathResults = explore.querySelector('#path-results');
  const traceSource = explore.querySelector('#trace-source');
  const comparison = explore.querySelector('#comparison-topic');
  const results = explore.querySelector('#compare-results');
  const status = explore.querySelector('#selection-status');
  const pathNames = new Map();
  const relatedTopics = new Map();
  let activeId;

  for (const note of records.querySelectorAll('.trace-note')) {
    pathNames.set(note.dataset.path, note.querySelector('.trace-label').textContent);
    if (!relatedTopics.has(note.dataset.path)) relatedTopics.set(note.dataset.path, []);
    relatedTopics.get(note.dataset.path).push(note.closest('article'));
  }

  for (const article of articles) {
    const label = article.dataset.label;
    const topic = document.createElement('button');
    topic.type = 'button';
    topic.className = 'quiet';
    topic.dataset.topic = article.id;
    topic.setAttribute('aria-pressed', 'false');
    topic.textContent = label;
    topics.append(topic);
    comparison.add(new Option(label, article.id));
    const back = document.createElement('button');
    back.type = 'button';
    back.className = 'quiet back-item';
    back.dataset.returnTo = article.id;
    back.hidden = true;
    back.textContent = 'Return to Read (' + label + ')';
    article.querySelector('.finding-header').append(back);
  }

  function setLocation(id) {
    if (location.hash !== '#' + id) history.replaceState(null, '', '#' + id);
  }

  function restoreRead() {
    records.append(...articles);
    for (const article of articles) {
      article.querySelector('[data-start]').hidden = false;
      article.querySelector('[data-return-to]').hidden = true;
    }
    explore.hidden = true;
    read.hidden = false;
  }

  function drawTrace(article) {
    pathTitle.textContent = article.querySelector('h3').textContent;
    pathYears.replaceChildren();
    const periods = article.querySelector('.periods');
    if (periods) {
      for (const period of periods.children) {
        const card = document.createElement('div');
        card.className = 'period';
        const year = document.createElement('strong');
        year.textContent = period.querySelector('h4').textContent;
        card.append(year, period.querySelector('p').cloneNode(true));
        pathYears.append(card);
      }
    }
    pathResults.replaceChildren();
    const notes = new Map([...article.querySelectorAll('.trace-note')].map(note => [note.dataset.path, note]));
    if (notes.size === 0) {
      const entry = document.createElement('li');
      entry.textContent = 'Study scope explains how the two visits were documented and what they can tell us.';
      pathResults.append(entry);
    } else {
      for (const [key, label] of pathNames) {
        const note = notes.get(key);
        const entry = document.createElement('li');
        const heading = document.createElement('strong');
        heading.textContent = label;
        entry.append(heading);
        if (note) {
          const kind = document.createElement('span');
          kind.className = 'path-kind';
          kind.textContent = note.querySelector('.trace-kind').textContent;
          const copy = document.createElement('p');
          copy.textContent = note.querySelector('.trace-copy').textContent;
          entry.className = 'is-linked';
          entry.append(kind, copy);
          const related = relatedTopics.get(key).filter(item => item !== article);
          if (related.length) {
            const links = document.createElement('div');
            links.className = 'path-related';
            for (const item of related) {
              const link = document.createElement('a');
              link.href = '#' + item.id;
              link.dataset.relatedTopic = item.id;
              link.textContent = item.dataset.label;
              links.append(link);
            }
            const intro = document.createElement('span');
            intro.textContent = 'Also on this topic';
            links.prepend(intro);
            entry.append(links);
          }
        }
        pathResults.append(entry);
      }
    }
    traceSource.hash = article.id;
  }

  function update() {
    records.append(...articles);
    const main = items.get(activeId);
    const second = items.get(comparison.value);
    const selected = second && second !== main ? [main, second] : [main];
    const name = main.dataset.label;
    for (const button of topics.children) {
      button.setAttribute('aria-pressed', String(button.dataset.topic === activeId));
    }
    drawTrace(main);
    results.replaceChildren(...selected);
    results.classList.toggle('paired', selected.length === 2);
    if (selected.length === 2) {
      status.textContent = 'Comparing ' + name + ' with ' + second.dataset.label + '.';
    } else if (second === main) {
      status.textContent = 'Showing ' + name + '. Choose a different second topic to compare.';
    } else {
      status.textContent = 'Showing ' + name + '.';
    }
    setLocation(main.id);
  }

  function returnToRead(id) {
    restoreRead();
    setLocation(id);
    items.get(id).querySelector('h3').focus();
  }

  topics.addEventListener('click', event => {
    const button = event.target.closest('[data-topic]');
    if (!button || button.dataset.topic === activeId) return;
    activeId = button.dataset.topic;
    update();
  });
  pathResults.addEventListener('click', event => {
    const link = event.target.closest('[data-related-topic]');
    if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    activeId = link.dataset.relatedTopic;
    update();
    pathTitle.focus();
  });
  traceSource.addEventListener('click', event => {
    event.preventDefault();
    items.get(activeId).querySelector('h3').focus();
  });
  comparison.addEventListener('change', update);
  explore.querySelector('#return-read').addEventListener('click', () => returnToRead(activeId));
  explore.addEventListener('click', event => {
    const button = event.target.closest('[data-return-to]');
    if (button) returnToRead(button.dataset.returnTo);
  });

  window.niameyExplore = id => {
    try {
      activeId = id;
      comparison.value = '';
      comparison.closest('details').open = false;
      for (const article of articles) {
        article.querySelector('[data-start]').hidden = true;
        article.querySelector('[data-return-to]').hidden = false;
      }
      update();
      explore.hidden = false;
      read.hidden = true;
      explore.querySelector('#explore-title').focus();
    } catch (error) {
      restoreRead();
      items.get(id)?.querySelector('h3').focus();
      throw error;
    }
  };
})();

