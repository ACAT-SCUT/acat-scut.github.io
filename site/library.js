(() => {
  const field = document.querySelector('.find input');
  const groups = Array.from(document.querySelectorAll('.shelf section'), section => ({
    section,
    link: document.querySelector('.contents a[href="#' + section.id + '"]'),
    rows: Array.from(section.querySelectorAll('li'), row => ({
      row, text: (section.querySelector('h2').textContent + ' ' + row.innerText).toLowerCase()
    }))
  }));
  function highlight() {
    const visible = groups.filter(g => !g.section.hidden);
    const current = visible.filter(g => g.section.getBoundingClientRect().top <= 85).pop() || visible[0];
    for (const group of groups) {
      if (group === current) group.link.setAttribute('aria-current', 'location');
      else group.link.removeAttribute('aria-current');
    }
  }
  function filter() {
    const words = field.value.trim().toLowerCase().split(/\s+/);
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
  field.addEventListener('input', filter);
  window.addEventListener('scroll', highlight, {passive:true});
  window.addEventListener('pageshow', filter);
  filter();
})();
