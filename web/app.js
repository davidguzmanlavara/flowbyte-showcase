// Menú móvil, sección activa y visor de imágenes. Sin dependencias externas.
(() => {
  const btn = document.querySelector('.menu-btn');
  const menu = document.getElementById('menu');
  btn.addEventListener('click', () => {
    const abierto = menu.classList.toggle('abierto');
    btn.setAttribute('aria-expanded', String(abierto));
  });
  menu.addEventListener('click', (e) => {
    if (e.target.tagName === 'A') { menu.classList.remove('abierto'); btn.setAttribute('aria-expanded', 'false'); }
  });

  const enlaces = [...menu.querySelectorAll('a')];
  const secciones = enlaces.map((a) => document.querySelector(a.getAttribute('href')));
  const obs = new IntersectionObserver((entradas) => {
    entradas.forEach((en) => {
      if (en.isIntersecting) {
        enlaces.forEach((a) => a.classList.toggle('activo', a.getAttribute('href') === '#' + en.target.id));
      }
    });
  }, { rootMargin: '-40% 0px -55% 0px' });
  secciones.forEach((s) => s && obs.observe(s));

  const visor = document.getElementById('visor');
  const vImg = visor.querySelector('img');
  document.querySelectorAll('.figura img').forEach((img) => {
    img.addEventListener('click', () => { vImg.src = img.src; vImg.alt = img.alt; visor.hidden = false; });
  });
  const cerrar = () => { visor.hidden = true; vImg.removeAttribute('src'); };
  visor.addEventListener('click', (e) => { if (e.target !== vImg) cerrar(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !visor.hidden) cerrar(); });
})();
