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

// Spotify's plain embed never autoplays. Its iFrame API can: load it once, on the first click.
// cb gets the API; onFail (optional) runs when the script cannot load, e.g. behind a blocker.
var withSpotify = (function () {
  var api = null, waiting = [];
  return function (cb, onFail) {
    if (api) return cb(api);
    waiting.push({ cb: cb, onFail: onFail });
    if (waiting.length > 1) return;
    window.onSpotifyIframeApiReady = function (a) {
      api = a;
      waiting.splice(0).forEach(function (w) { w.cb(a); });
    };
    var sc = document.createElement('script');
    sc.src = 'https://open.spotify.com/embed/iframe-api/v1';
    sc.async = true;
    sc.onerror = function () {
      sc.remove();
      waiting.splice(0).forEach(function (w) { if (w.onFail) w.onFail(); });
    };
    document.head.appendChild(sc);
  };
})();
var SPOTIFY_EMBED = /open\.spotify\.com\/embed\/(track|album|artist|playlist|episode)\/([A-Za-z0-9]+)/;

// Listen bar: the play button opens a "Now playing" row with the embedded player.
// Clicking the same button again closes it.
// SoundCloud starts by itself (auto_play=true). Spotify's plain embed never autoplays,
// so Spotify tracks use Spotify's iFrame API and call play() once the player is ready.
(function () {
  var box = document.getElementById('now-playing');
  if (!box) return;
  var frame = box.querySelector('.np-frame');
  var title = box.querySelector('.np-title');
  var buttons = document.querySelectorAll('.play[data-embed]');
  var controller = null;      // current Spotify controller

  function stop() {
    if (controller) { try { controller.destroy(); } catch (e) {} controller = null; }
    frame.innerHTML = '';
    box.hidden = true;
    buttons.forEach(function (b) {
      b.setAttribute('aria-pressed', 'false');
      b.closest('.track').classList.remove('is-playing');
    });
  }

  function plainIframe(b) {
    var iframe = document.createElement('iframe');
    iframe.src = b.dataset.embed;
    iframe.height = b.dataset.height;
    iframe.className = 'embed';
    iframe.title = b.dataset.title;
    iframe.allow = 'autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';
    frame.appendChild(iframe);
  }

  function spotifyPlayer(b, m) {
    var host = document.createElement('div');
    frame.appendChild(host);
    var mine = b;
    withSpotify(function (api) {
      // The visitor may have closed it or picked another track meanwhile.
      if (mine.getAttribute('aria-pressed') !== 'true' || !host.isConnected) return;
      api.createController(host, { uri: 'spotify:' + m[1] + ':' + m[2], width: '100%', height: b.dataset.height }, function (c) {
        controller = c;
        var started = false;
        c.addListener('ready', function () {
          if (started) return;
          started = true;
          c.play();
        });
        var el = frame.querySelector('iframe');
        if (el) { el.classList.add('embed', 'embed--spotify'); el.title = b.dataset.title; }
      });
    });
  }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      var on = b.getAttribute('aria-pressed') === 'true';
      stop();
      if (on) return;
      title.textContent = b.dataset.title;
      box.hidden = false;
      b.setAttribute('aria-pressed', 'true');
      b.closest('.track').classList.add('is-playing');
      var m = b.dataset.embed.match(SPOTIFY_EMBED);
      if (m) spotifyPlayer(b, m); else plainIframe(b);
    });
  });
})();

// Project pages: a player (iframe) only loads after a click on its button.
// An iframe catches the mouse wheel; until the click the page scrolls normally over it.
var spotifyPlayers = [];   // on a page with several Spotify players only one plays at a time

document.querySelectorAll('.facade').forEach(function (btn) {
  function plain(target) {
    var f = document.createElement('iframe');
    f.title = btn.dataset.title;
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    f.referrerPolicy = 'strict-origin-when-cross-origin';
    f.className = btn.classList.contains('embed--spotify') ? 'embed embed--spotify' : 'embed';
    f.style.cssText = btn.getAttribute('style') + ';width:100%;border:0;display:block;background:#111111';
    f.src = btn.dataset.src;
    target.replaceWith(f);
    f.focus();
  }

  // Spotify: build the player through the API and press play once it is ready.
  function spotify(m) {
    var height = parseInt(btn.style.height, 10);
    var wrap = document.createElement('div');
    var host = document.createElement('div');
    wrap.className = 'embed--spotify';
    wrap.style.cssText = 'height:' + height + 'px;overflow:hidden;background:#111111';
    wrap.appendChild(host);
    btn.replaceWith(wrap);
    withSpotify(function (api) {
      api.createController(host, { uri: 'spotify:' + m[1] + ':' + m[2], width: '100%', height: height }, function (c) {
        var started = false, playing = false;
        spotifyPlayers.push(c);
        c.addListener('ready', function () {
          if (started) return;
          started = true;
          c.play();
        });
        c.addListener('playback_update', function (e) {
          var now = !e.data.isPaused;
          if (now && !playing) spotifyPlayers.forEach(function (o) { if (o !== c) o.pause(); });
          playing = now;
        });
        var el = wrap.querySelector('iframe');
        if (el) { el.classList.add('embed', 'embed--spotify'); el.title = btn.dataset.title; el.focus(); }
      });
    }, function () { plain(wrap); });
  }

  btn.addEventListener('click', function () {
    var m = btn.dataset.src.match(SPOTIFY_EMBED);
    if (m) spotify(m); else plain(btn);
  });
});
