(() => {
  if (location.origin !== 'https://acat-scut.github.io') return;

  const footer = document.querySelector('footer');
  if (!footer) return;

  const counter = document.createElement('img');
  counter.className = 'site-visit-count';
  counter.alt = '累计访问';
  counter.height = 20;
  counter.referrerPolicy = 'no-referrer';
  counter.addEventListener('load', () => footer.append(counter), { once: true });

  // Keep the original counter address to preserve the existing total.
  counter.src = 'https://hits.sh/acat-scut.github.io/index.html.svg?style=flat-square&label='
      + encodeURIComponent('累计访问') + '&labelColor=59616a&color=0f3d75';
})();
