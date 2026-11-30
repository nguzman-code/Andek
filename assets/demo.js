/* Demo de animaciones (solo demo-animaciones.html) */
(function () {
  var sinMovimiento = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Aparición al llegar a cada bloque (y disparo de gráficos)
  var animables = document.querySelectorAll('.dm-rv, .dm-flujo, .dm-res-card, [data-dm-diag]');
  if ('IntersectionObserver' in window && !sinMovimiento) {
    var io = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-visto'); io.unobserve(en.target); }
      });
    }, { threshold: 0.25 });
    animables.forEach(function (el) { io.observe(el); });
  } else {
    animables.forEach(function (el) { el.classList.add('is-visto'); });
  }

  // Contadores
  var contar = function (el) {
    var fin = Number(el.getAttribute('data-dm-contar')), pre = el.getAttribute('data-prefijo') || '', suf = el.getAttribute('data-sufijo') || '';
    var t0 = null, dur = 1800;
    var paso = function (t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur), v = Math.round(fin * (1 - Math.pow(1 - k, 3)));
      el.textContent = pre + v.toLocaleString('es-CL') + suf;
      if (k < 1) requestAnimationFrame(paso);
    };
    requestAnimationFrame(paso);
  };
  var contadores = document.querySelectorAll('[data-dm-contar]');
  if ('IntersectionObserver' in window && !sinMovimiento) {
    var ioC = new IntersectionObserver(function (en) {
      en.forEach(function (x) { if (x.isIntersecting) { contar(x.target); ioC.unobserve(x.target); } });
    }, { threshold: 0.5 });
    contadores.forEach(function (el) {
      el.textContent = (el.getAttribute('data-prefijo') || '') + '0' + (el.getAttribute('data-sufijo') || '');
      ioC.observe(el);
    });
  }

  // Palabra que se escribe sola
  var tipeo = document.querySelector('[data-dm-tipeo]');
  if (tipeo && !sinMovimiento) {
    var palabras = tipeo.getAttribute('data-dm-tipeo').split('|'), p = 0, n = palabras[0].length, borrando = false;
    var ciclo = function () {
      var w = palabras[p];
      if (!borrando) {
        n++;
        if (n > w.length) { borrando = true; return setTimeout(ciclo, 1600); }
      } else {
        n--;
        if (n === 0) { borrando = false; p = (p + 1) % palabras.length; return setTimeout(ciclo, 250); }
      }
      tipeo.textContent = palabras[p].slice(0, n) || '​';
      setTimeout(ciclo, borrando ? 45 : 90);
    };
    setTimeout(function () { borrando = true; ciclo(); }, 2200);
  }

  // Indicador de pasos fijo: marca el paso visible
  var indicador = document.querySelectorAll('.dm-indicador li');
  var pasos = document.querySelectorAll('.dm-paso');
  if (indicador.length && 'IntersectionObserver' in window) {
    var ioP = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (x.isIntersecting) {
          var i = x.target.getAttribute('data-paso');
          indicador.forEach(function (li) { li.classList.toggle('is-activo', li.getAttribute('data-paso') === i); });
        }
      });
    }, { rootMargin: '-45% 0px -45% 0px' });
    pasos.forEach(function (el) { ioP.observe(el); });
    indicador.forEach(function (li) {
      li.style.cursor = 'pointer';
      li.addEventListener('click', function () {
        var destino = document.querySelector('.dm-paso[data-paso="' + li.getAttribute('data-paso') + '"]');
        if (destino) destino.scrollIntoView({ behavior: 'smooth' });
      });
    });
  }
})();
