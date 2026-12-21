// Homepage accordion: one row open at a time; #hash in the address opens that row.
// Opening a row scrolls it to the top of the screen; closing does not scroll.
// The look of an open row follows aria-expanded in site.css.
(function () {
  var heads = document.querySelectorAll('.row-head');
  if (!heads.length) return;

  function scrollToRow(slug, smooth) {
    var el = document.getElementById(slug);
    if (!el) return;
    // Wait a moment so the previous row has closed and the layout has settled.
    setTimeout(function () {
      el.scrollIntoView({ behavior: smooth ? 'smooth' : 'auto', block: 'start' });
    }, 60);
  }

  function setOpen(slug, scroll) {
    heads.forEach(function (h) {
      var on = h.dataset.row === slug;
      h.setAttribute('aria-expanded', on ? 'true' : 'false');
      var body = document.getElementById('row-' + h.dataset.row);
      if (body) body.hidden = !on;
    });
    if (scroll && slug) scrollToRow(slug, scroll === 'smooth');
  }

  heads.forEach(function (h) {
    h.addEventListener('click', function () {
      var open = h.getAttribute('aria-expanded') === 'true';
      if (open) {
        setOpen(null, false);
      } else {
        setOpen(h.dataset.row, 'smooth');
        history.replaceState(null, '', '#' + h.dataset.row);
      }
    });
  });

  document.querySelectorAll('[data-open]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      setOpen(a.dataset.open, 'smooth');
      history.replaceState(null, '', '#' + a.dataset.open);
    });
  });

  function fromHash() {
    var hash = location.hash.replace('#', '');
    if (hash && document.getElementById('row-' + hash)) setOpen(hash, 'auto');
  }
  window.addEventListener('hashchange', fromHash);
  fromHash();
})();

// Listen bar: the play button opens a "Now playing" row with the embedded player.
// Clicking the same button again closes it.
(function () {
  var box = document.getElementById('now-playing');
  if (!box) return;
  var frame = box.querySelector('.np-frame');
  var title = box.querySelector('.np-title');
  var buttons = document.querySelectorAll('.play[data-embed]');

  function stop() {
    frame.innerHTML = '';
    box.hidden = true;
    buttons.forEach(function (b) {
      b.setAttribute('aria-pressed', 'false');
      b.closest('.track').classList.remove('is-playing');
    });
  }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      var on = b.getAttribute('aria-pressed') === 'true';
      stop();
      if (on) return;
      var spotify = b.dataset.embed.indexOf('spotify.com') !== -1;
      var iframe = document.createElement('iframe');
      iframe.src = b.dataset.embed;
      iframe.height = b.dataset.height;
      iframe.className = 'embed' + (spotify ? ' embed--spotify' : '');
      iframe.title = b.dataset.title;
      iframe.allow = 'autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';
      frame.appendChild(iframe);
      title.textContent = b.dataset.title;
      box.hidden = false;
      b.setAttribute('aria-pressed', 'true');
      b.closest('.track').classList.add('is-playing');
    });
  });
})();
