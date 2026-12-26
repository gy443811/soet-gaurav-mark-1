document.addEventListener('DOMContentLoaded', function () {

  /* ---------- Mobile nav toggle ---------- */
  var toggle = document.getElementById('navToggle');
  var navList = document.getElementById('navList');
  if (toggle && navList) {
    toggle.addEventListener('click', function () {
      navList.classList.toggle('open');
      var expanded = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!expanded));
    });
    // tap-to-expand dropdowns on mobile
    document.querySelectorAll('.has-dropdown > a').forEach(function (link) {
      link.addEventListener('click', function (e) {
        if (window.innerWidth <= 720) {
          e.preventDefault();
          link.parentElement.classList.toggle('open');
        }
      });
    });
  }

  /* ---------- Generic carousel (Labs & Infrastructure) ---------- */
  document.querySelectorAll('[data-carousel]').forEach(function (root) {
    var slides = root.querySelectorAll('.carousel-slide');
    var thumbs = root.querySelectorAll('.carousel-thumbs button');
    var dots = root.querySelectorAll('.carousel-dots button');
    var index = 0;

    function show(i) {
      index = (i + slides.length) % slides.length;
      slides.forEach(function (s, n) { s.classList.toggle('active', n === index); });
      thumbs.forEach(function (t, n) { t.classList.toggle('active', n === index); });
      dots.forEach(function (d, n) { d.classList.toggle('active', n === index); });
    }

    var prev = root.querySelector('.carousel-arrow.prev');
    var next = root.querySelector('.carousel-arrow.next');
    if (prev) prev.addEventListener('click', function () { show(index - 1); });
    if (next) next.addEventListener('click', function () { show(index + 1); });
    thumbs.forEach(function (t, n) { t.addEventListener('click', function () { show(n); }); });
    dots.forEach(function (d, n) { d.addEventListener('click', function () { show(n); }); });

    if (slides.length) show(0);
  });

  /* ---------- Faculty directory: search + specialization filter ---------- */
  var facultySearch = document.getElementById('facultySearch');
  var facultySpec = document.getElementById('facultySpec');
  var facultyCards = document.querySelectorAll('[data-faculty-card]');

  function filterFaculty() {
    var term = facultySearch ? facultySearch.value.trim().toLowerCase() : '';
    var spec = facultySpec ? facultySpec.value : '';
    facultyCards.forEach(function (card) {
      var name = (card.dataset.name || '').toLowerCase();
      var desig = (card.dataset.designation || '').toLowerCase();
      var cardSpec = card.dataset.spec || '';
      var matchesText = !term || name.indexOf(term) !== -1 || desig.indexOf(term) !== -1;
      var matchesSpec = !spec || cardSpec === spec;
      card.style.display = (matchesText && matchesSpec) ? '' : 'none';
    });
  }
  if (facultySearch) facultySearch.addEventListener('input', filterFaculty);
  if (facultySpec) facultySpec.addEventListener('change', filterFaculty);

  /* ---------- Committees: master-detail tabs ---------- */
  var committeeTabs = document.querySelectorAll('[data-committee-tab]');
  var committeePanels = document.querySelectorAll('[data-committee-panel]');

  function activateCommittee(slug) {
    committeeTabs.forEach(function (t) { t.classList.toggle('active', t.dataset.committeeTab === slug); });
    committeePanels.forEach(function (p) { p.classList.toggle('active', p.dataset.committeePanel === slug); });
  }
  committeeTabs.forEach(function (tab) {
    tab.addEventListener('click', function () { activateCommittee(tab.dataset.committeeTab); });
  });
  var params = new URLSearchParams(window.location.search);
  var requested = params.get('c');
  if (requested && document.querySelector('[data-committee-tab="' + requested + '"]')) {
    activateCommittee(requested);
  }

  /* ---------- Gallery lightbox ---------- */
  var lightbox = document.getElementById('lightbox');
  if (lightbox) {
    var lightboxImg = lightbox.querySelector('img');
    document.querySelectorAll('[data-lightbox]').forEach(function (item) {
      item.addEventListener('click', function () {
        var src = item.dataset.lightbox;
        if (src) {
          lightboxImg.src = src;
          lightbox.classList.add('open');
        }
      });
    });
    lightbox.addEventListener('click', function () { lightbox.classList.remove('open'); });
  }
});
