// ==========================================================
// borakaanaras — ortak script
// ==========================================================

function store(key, value) {
  try {
    if (value === undefined) return localStorage.getItem(key);
    localStorage.setItem(key, value);
  } catch (e) { return null; }
}

// Tema ve dil. Tema varsayılanı koyu; dil varsayılanı tarayıcı dili.
(function () {
  var root = document.documentElement;
  root.setAttribute('data-theme', store('theme') || 'dark');
  var browserLang = (navigator.language || 'tr').toLowerCase();
  root.lang = store('lang') || (browserLang.indexOf('tr') === 0 ? 'tr' : 'en');
  root.classList.add('js');
})();

// ---------- Dil (TR / EN) ----------
// Türkçe metin HTML'de durur, İngilizcesi aynı elemanın data-en özelliğindedir.
// Öznitelikler için: data-en-placeholder, data-en-aria-label, data-en-alt, data-en-content.
var I18N_ATTRS = ['placeholder', 'aria-label', 'alt', 'content'];
var onLangChange = [];

function applyLang(lang) {
  var en = lang === 'en';
  document.documentElement.lang = lang;

  document.querySelectorAll('[data-en]').forEach(function (el) {
    var isTitle = el.tagName === 'TITLE';
    if (el.dataset.tr === undefined) el.dataset.tr = isTitle ? el.textContent : el.innerHTML;
    var value = en ? el.dataset.en : el.dataset.tr;
    if (isTitle) el.textContent = value; else el.innerHTML = value;
  });

  I18N_ATTRS.forEach(function (attr) {
    var key = 'data-en-' + attr, keep = 'data-tr-' + attr;
    document.querySelectorAll('[' + key + ']').forEach(function (el) {
      if (!el.hasAttribute(keep)) el.setAttribute(keep, el.getAttribute(attr) || '');
      el.setAttribute(attr, en ? el.getAttribute(key) : el.getAttribute(keep));
    });
  });

  document.querySelectorAll('[data-lang]').forEach(function (btn) {
    btn.setAttribute('aria-pressed', btn.getAttribute('data-lang') === lang ? 'true' : 'false');
  });

  onLangChange.forEach(function (fn) { fn(lang); });
}

document.addEventListener('DOMContentLoaded', function () {
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Tema butonu
  document.querySelectorAll('.theme-toggle').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      store('theme', next);
    });
  });

  // Dil butonları
  document.querySelectorAll('[data-lang]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var lang = btn.getAttribute('data-lang');
      store('lang', lang);
      applyLang(lang);
    });
  });

  // Mobil menü
  var menuBtn = document.querySelector('.menu-btn');
  var links = document.querySelector('.nav-links');
  if (menuBtn && links) {
    menuBtn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Aktif menü linki
  var page = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-links a').forEach(function (a) {
    if (a.getAttribute('href').replace('./', '') === page) a.classList.add('active');
  });

  // Kaydırınca header çizgisi + yukarı çık butonu
  var header = document.querySelector('.site-header');
  var toTop = document.querySelector('.to-top');
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle('scrolled', y > 8);
    if (toTop) toTop.classList.toggle('show', y > 500);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (toTop) toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  // Yıl
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Yazıp silerek dönen başlık (ana sayfa): data-words / data-words-en
  var typed = document.querySelector('.typed[data-words]');
  if (typed) {
    var timer = null, words = [], w = 0, i = 0, deleting = false;
    var tick = function () {
      var word = words[w];
      typed.textContent = word.slice(0, i);
      var delay = deleting ? 35 : 70;
      if (!deleting && i >= word.length) { deleting = true; delay = 1800; }
      else if (deleting && i <= 0) { deleting = false; w = (w + 1) % words.length; delay = 400; }
      i = Math.max(0, i + (deleting ? -1 : 1));
      timer = setTimeout(tick, delay);
    };
    onLangChange.push(function (lang) {
      words = JSON.parse(typed.getAttribute(lang === 'en' && typed.hasAttribute('data-words-en') ? 'data-words-en' : 'data-words'));
      clearTimeout(timer);
      w = 0; i = 0; deleting = false;
      if (reduce) typed.textContent = words[0]; else tick();
    });
  }

  // Blog: arama + kategori filtresi
  var list = document.querySelector('[data-posts]');
  if (list) {
    var search = document.querySelector('.search input');
    var filterBtns = document.querySelectorAll('.filters button');
    var empty = document.querySelector('.empty');
    var cat = 'all';
    var filter = function () {
      var q = (search && search.value || '').trim().toLocaleLowerCase();
      var shown = 0;
      list.querySelectorAll('[data-cat]').forEach(function (item) {
        var ok = (cat === 'all' || item.dataset.cat === cat) && (!q || item.textContent.toLocaleLowerCase().indexOf(q) !== -1);
        item.style.display = ok ? '' : 'none';
        if (ok) shown++;
      });
      if (empty) empty.style.display = shown ? 'none' : 'block';
    };
    filterBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        cat = b.dataset.filter;
        filterBtns.forEach(function (x) { x.classList.toggle('on', x === b); });
        filter();
      });
    });
    if (search) search.addEventListener('input', filter);
    onLangChange.push(filter);
  }

  applyLang(root.lang);

  // Kaydırınca görünme
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }
});
