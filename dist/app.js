const grid = document.querySelector('#grid');
const search = document.querySelector('#search');
const count = document.querySelector('#count');
const empty = document.querySelector('#empty');
const dialog = document.querySelector('#icon-dialog');
const preview = document.querySelector('#preview');
const snippet = document.querySelector('#snippet');
const status = document.querySelector('#copy-status');
let icons = [];
function render() {
  const term = search.value.trim().toLowerCase();
  const matches = icons.filter(icon => icon.name.includes(term));
  count.textContent = `${matches.length} ${matches.length === 1 ? 'icon' : 'icons'}`;
  empty.hidden = matches.length !== 0;
  grid.replaceChildren(...matches.map(icon => {
    const button = document.createElement('button');
    button.type = 'button'; button.className = 'icon-card';
    const mark = document.createElement('span'); mark.className = `source-icon si-${icon.name}`; mark.setAttribute('aria-hidden', 'true');
    const label = document.createElement('span'); label.className = 'icon-name'; label.textContent = icon.name;
    button.append(mark, label); button.setAttribute('aria-label', `${icon.name}: view and copy`);
    button.addEventListener('click', () => {
      document.querySelector('#dialog-title').textContent = icon.name;
      preview.className = `dialog-icon source-icon si-${icon.name}`; preview.style.color = '';
      snippet.textContent = `<span class="source-icon si-${icon.name}" aria-hidden="true"></span>`;
      status.textContent = ''; dialog.showModal();
    });
    return button;
  }));
}
search.addEventListener('input', render);
document.querySelector('#close').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
document.querySelectorAll('[data-color]').forEach(button => button.addEventListener('click', () => { preview.style.color = button.dataset.color; }));
document.querySelector('#copy').addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(snippet.textContent); status.textContent = 'Copied to clipboard.'; }
  catch { status.textContent = 'Select and copy the code above.'; }
});
fetch('icons.json').then(response => { if (!response.ok) throw Error('Catalog unavailable'); return response.json(); }).then(data => { icons = data; render(); }).catch(() => { count.textContent = 'The icon catalog could not be loaded.'; });
