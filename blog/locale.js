(() => {
  const content = document.getElementById('blog-content');
  const english = document.getElementById('blog-content-en');
  const russian = content.cloneNode(true);
  let language = 'ru';

  function showLocale() {
    const requested = document.documentElement.lang === 'en' ? 'en' : 'ru';
    if (requested === language) return;
    language = requested;
    const selected = language === 'en' ? english.content : russian;
    content.replaceChildren(...selected.cloneNode(true).childNodes);
  }

  showLocale();
  new MutationObserver(showLocale).observe(document.documentElement, {
    attributes: true,
    attributeFilter: ['lang'],
  });
})();
