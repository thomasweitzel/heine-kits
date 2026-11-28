(() => {
  const dialog = document.querySelector('[data-search]');
  const input = dialog.querySelector('input[name=q]');
  const trigger = document.querySelector('[data-search-open]');

  function openSearch() {
    if (!dialog.open) dialog.showModal();
    input.focus();
  }

  function syncDialog() {
    const query = new URLSearchParams(window.location.search).get('q');
    if (query) openSearch();
    else if (dialog.open) dialog.close();
  }

  function closeSearch() {
    dialog.querySelector('.search-form').reset();
    dialog.close();
  }

  trigger.addEventListener('click', openSearch);
  dialog.querySelector('[data-search-close]').addEventListener('click', closeSearch);
  dialog.addEventListener('cancel', event => {
    event.preventDefault();
    closeSearch();
  });
  document.addEventListener('keydown', event => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      openSearch();
    }
  });
  window.addEventListener('popstate', syncDialog);
  trigger.hidden = false;
  syncDialog();
})();
