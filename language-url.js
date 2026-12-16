/* Keep links to the former English URLs working on the static host. */
(() => {
  const url = new URL(window.location.href);
  if (url.searchParams.get('lang') !== 'en') return;
  url.searchParams.delete('lang');
  url.pathname = url.pathname.replace(/(?:index\.html)?$/, 'en.html');
  window.location.replace(url.href);
})();
