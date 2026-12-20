// Homepage accordion: one row open at a time; #hash in the address opens that row.
// The icon size follows aria-expanded in site.css.
(function () {
  var heads = document.querySelectorAll('.row-head');
  if (!heads.length) return;

  function setOpen(slug, scroll) {
    heads.forEach(function (h) {
      var on = h.dataset.row === slug;
      h.setAttribute('aria-expanded', on ? 'true' : 'false');
      var body = document.getElementById('row-' + h.dataset.row);
      if (body) body.hidden = !on;
    });
    if (scroll && slug) document.getElementById(slug).scrollIntoView({ block: 'start' });
  }

  heads.forEach(function (h) {
    h.addEventListener('click', function () {
      var open = h.getAttribute('aria-expanded') === 'true';
      setOpen(open ? null : h.dataset.row, false);
      if (!open) history.replaceState(null, '', '#' + h.dataset.row);
    });
  });

  document.querySelectorAll('[data-open]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      setOpen(a.dataset.open, true);
      history.replaceState(null, '', '#' + a.dataset.open);
    });
  });

  function fromHash() {
    var hash = location.hash.replace('#', '');
    if (hash && document.getElementById('row-' + hash)) setOpen(hash, true);
  }
  window.addEventListener('hashchange', fromHash);
  fromHash();
})();
