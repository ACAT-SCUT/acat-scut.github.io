(() => {
  const field = document.querySelector('.find input');
  const normalize = text => text.normalize('NFKC').toLowerCase().replace(/[-_.\s]+/g, '');
  const groups = Array.from(document.querySelectorAll('.shelf section'), section => ({
    section,
    link: document.querySelector('.contents a[href="#' + section.id + '"]'),
    rows: Array.from(section.querySelectorAll('li'), row => ({
      row, text: normalize(section.querySelector('h2').textContent + ' ' + row.innerText)
    }))
  }));
  function highlight() {
    const visible = groups.filter(g => !g.section.hidden);
    const atEnd = scrollY > 0 && scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
    const current = atEnd ? visible[visible.length - 1] : visible.filter(g => g.section.getBoundingClientRect().top <= 85).pop() || visible[0];
    for (const group of groups) {
      if (group === current) group.link.setAttribute('aria-current', 'location');
      else group.link.removeAttribute('aria-current');
    }
  }
  function filter() {
    const words = field.value.trim().split(/\s+/).map(normalize);
    document.querySelector('.shelf').classList.toggle('filtered', !!field.value.trim());
    let count = 0;
    for (const group of groups) {
      const before = count;
      for (const {row, text} of group.rows) {
        row.hidden = !words.every(word => text.includes(word));
        if (!row.hidden) count++;
      }
      group.section.hidden = group.link.hidden = count === before;
    }
    document.querySelector('.find output').textContent = count + ' 项';
    document.querySelector('.empty').hidden = count !== 0;
    highlight();
  }
  document.querySelector('.find').hidden = false;
  document.querySelector('.related').addEventListener('click', event => {
    const link = event.target.closest('a');
    if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (document.getElementById(link.hash.slice(1))?.hidden) {
      field.value = '';
      filter();
    }
  });
  window.addEventListener('resize', highlight);
  field.addEventListener('input', filter);
  window.addEventListener('scroll', highlight, {passive:true});
  window.addEventListener('pageshow', filter);
  filter();
})();
