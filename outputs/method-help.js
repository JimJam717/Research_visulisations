// Keep the full glossary in Read when scripts or native dialogs are unavailable.
(() => {
  const terms = document.querySelectorAll('.method-term');
  const dialog = document.createElement('dialog');
  if (!terms.length || typeof dialog.showModal !== 'function') return;

  dialog.id = 'method-help';
  dialog.setAttribute('aria-labelledby', 'method-name');
  const title = document.createElement('h2');
  title.id = 'method-name';
  title.tabIndex = -1;
  title.autofocus = true;
  const explanation = document.createElement('div');
  const close = document.createElement('button');
  close.type = 'button';
  close.textContent = 'Close explanation';
  close.addEventListener('click', () => dialog.close());
  dialog.append(title, explanation, close);
  document.body.append(dialog);

  // Use the same explanation in both views. Native dialogs handle Escape and focus return.
  for (const anchor of document.querySelectorAll('#read .task, #explore-title')) {
    const row = document.createElement('div');
    row.className = 'method-shortcuts';
    row.append('Explain');
    for (const term of terms) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'secondary';
      button.textContent = term.querySelector('summary').textContent;
      button.setAttribute('aria-haspopup', 'dialog');
      button.addEventListener('click', () => {
        title.textContent = button.textContent;
        explanation.replaceChildren(term.querySelector('div').cloneNode(true));
        dialog.showModal();
        dialog.scrollTop = 0;
      });
      row.append(button);
    }
    anchor.after(row);
  }
})();
