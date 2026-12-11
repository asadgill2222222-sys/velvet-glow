const menu = document.querySelector('#menu');
const toggle = document.querySelector('.toggle');
toggle.addEventListener('click', () => {
  menu.hidden = false;
  menu.showModal();
  toggle.setAttribute('aria-expanded', 'true');
});
menu.querySelector('.dismiss').addEventListener('click', () => menu.close());
menu.addEventListener('close', () => {
  menu.hidden = true;
  toggle.setAttribute('aria-expanded', 'false');
  toggle.focus();
});
const floatingLink = document.querySelector('.float');
const hero = document.querySelector('.hero');
const closing = document.querySelector('.closing .primary');
function updateFloatingLink() {
  const box = closing.getBoundingClientRect();
  const show = hero.getBoundingClientRect().bottom <= 0 && (box.top >= innerHeight || box.bottom <= 0);
  floatingLink.inert = !show;
  floatingLink.tabIndex = show ? 0 : -1;
  floatingLink.classList.toggle('visible', show);
}
const visibility = new IntersectionObserver(updateFloatingLink);
visibility.observe(hero);
visibility.observe(closing);
const seams = new IntersectionObserver(entries => {
  for (const entry of entries) if (entry.isIntersecting) {
    entry.target.classList.add('draw');
    seams.unobserve(entry.target);
  }
});
document.querySelectorAll('.step').forEach(step => seams.observe(step));
const lightbox = document.querySelector('#lightbox');
if (lightbox) {
  lightbox.querySelector('button').addEventListener('click', () => lightbox.close());
  document.querySelectorAll('.enlarge').forEach(link => link.addEventListener('click', event => {
    event.preventDefault();
    const image = new Image();
    image.src = link.href;
    image.alt = link.querySelector('img').alt;
    lightbox.querySelector('div').replaceChildren(image);
    lightbox.showModal();
  }));
}

menu.addEventListener('keydown', event => {
  if (event.key !== 'Tab') return;
  const items = [...menu.querySelectorAll('a,button')];
  const first = items[0], last = items.at(-1);
  if (event.shiftKey && document.activeElement === first) {
    event.preventDefault();
    last.focus();
  } else if (!event.shiftKey && document.activeElement === last) {
    event.preventDefault();
    first.focus();
  }
});

const homeImage = document.querySelector('.stage img[data-wide-alt]');
if (homeImage) {
  const wideHero = window.matchMedia('(min-width: 900px)');
  function updateHeroAlt() {
    homeImage.alt = wideHero.matches ? homeImage.dataset.wideAlt : homeImage.dataset.mobileAlt;
  }
  updateHeroAlt();
  wideHero.addEventListener('change', updateHeroAlt);
}
