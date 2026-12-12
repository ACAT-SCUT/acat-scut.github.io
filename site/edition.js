const toggle = document.querySelector('.more');
if (toggle) {
  const small = matchMedia('(max-width: 600px)');
  const links = document.getElementById('links');
  function sync() {
    toggle.hidden = !small.matches;
    links.hidden = small.matches && toggle.getAttribute('aria-expanded') !== 'true';
  }
  toggle.addEventListener('click', () => {
    toggle.setAttribute('aria-expanded', String(links.hidden));
    sync();
  });
  small.addEventListener('change', sync);
  sync();
}

const back = document.querySelector('.back-to-top');
if (back) {
  function checkScroll() {
    back.hidden = scrollY < innerHeight * 0.65;
  }
  addEventListener('scroll', checkScroll, {passive:true});
  checkScroll();
}
