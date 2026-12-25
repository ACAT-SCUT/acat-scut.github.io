(() => {
  const panel = document.querySelector('.news-window');
  if (!panel || !window.ResizeObserver) return;
  const rows = [...panel.querySelectorAll('li')].slice(0, 6);
  if (!rows.length) return;

  // Only supplement overlay scrollbars, which can disappear when idle.
  const section = panel.closest('#updates');
  function showPosition() {
    const {clientHeight, scrollHeight, scrollTop} = panel;
    const overlay = panel.offsetWidth === panel.clientWidth;
    const height = overlay && clientHeight < scrollHeight
      ? clientHeight * clientHeight / scrollHeight : 0;
    section.style.setProperty('--news-thumb', height + 'px');
    if (height) {
      const offset = scrollTop * clientHeight / scrollHeight;
      section.style.setProperty('--news-top', panel.offsetTop + offset + 'px');
    }
  }
  panel.addEventListener('scroll', showPosition, {passive: true});
  const positionObserver = new ResizeObserver(showPosition);
  positionObserver.observe(panel);
  positionObserver.observe(panel.querySelector('ul'));

  // Text wrapping changes with the panel width and font size.
  function fitNews() {
    const height = rows[rows.length - 1].getBoundingClientRect().bottom
      - rows[0].getBoundingClientRect().top;
    panel.style.setProperty('--news-height', Math.ceil(height) + 'px');
  }
  const observer = new ResizeObserver(fitNews);
  rows.forEach(row => observer.observe(row));
  fitNews();
})();
