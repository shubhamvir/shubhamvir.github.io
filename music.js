/* =====================================================================
   BACKGROUND MUSIC
   Paste your YouTube playlist link between the quotes on the next line.
   Example: "https://www.youtube.com/playlist?list=PLxxxxxxxxxxxxxxxx"
   Leave it empty and the music feature stays hidden.
   ===================================================================== */
var PLAYLIST_LINK = "https://www.youtube.com/playlist?list=PLPInO8Ttk1WvKJWQYp6nlydvW_WT2QtmF";

/* ---------------------------------------------------------------------
   AD-FREE OPTION: play your own audio files instead of YouTube.
   1. Upload MP3 files into a folder called "music" in this repository.
   2. List them below, each in quotes with a comma after it, for example:
        "music/track-one.mp3",
        "music/track-two.mp3",
   When this list has files, they play instead of the YouTube playlist:
   no ads, still shuffled. The file name is shown as the track title.
   --------------------------------------------------------------------- */
var TRACKS = [

];

/* Starting volume, 0 to 100. */
var START_VOLUME = 35;

/* Nothing below needs editing. ======================================= */
(function () {
  var m = String(PLAYLIST_LINK).match(/[?&]list=([\w-]+)/);
  var LIST = m ? m[1] : (/^[\w-]{10,}$/.test(PLAYLIST_LINK.trim()) ? PLAYLIST_LINK.trim() : "");
  var FILES = (window.TRACKS || []).filter(function (t) { return typeof t === "string" && t.trim(); });
  if (!LIST && !FILES.length) return;

  var KEY = "sv-music";
  function getPref() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function setPref(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  var css = [
    ".mu{position:fixed;z-index:60;right:max(16px,env(safe-area-inset-right,0px));bottom:calc(16px + env(safe-area-inset-bottom,0px));font-family:var(--body,system-ui,sans-serif);color:var(--ink,#1e2630)}",
    "@media (max-width:820px){.mu{bottom:calc(76px + env(safe-area-inset-bottom,0px));right:12px}}",
    ".mu-card{width:min(340px,calc(100vw - 24px));background:var(--card,#fbf9f3);border:1px solid var(--line,#dbd4c3);border-left:4px solid var(--teal,#2aa99c);border-radius:var(--r,8px);box-shadow:0 1px 0 rgba(30,38,48,.04),0 18px 40px -18px rgba(60,48,20,.45);padding:1rem 1.1rem}",
    ".mu-card[hidden],.mu-pill[hidden]{display:none}",
    ".mu-in{animation:mu-up .28s ease-out}",
    "@keyframes mu-up{from{opacity:0;transform:translateY(10px)}}",
    ".mu-k{display:flex;align-items:center;gap:.5rem;font-family:var(--cond,sans-serif);font-weight:600;font-size:.76rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted,#7d838a)}",
    ".mu-k svg{width:16px;height:16px;color:var(--teal-ink,#17675f)}",
    ".mu-t{font-family:var(--wide,sans-serif);font-weight:600;font-size:1.2rem;line-height:1.2;margin:.35rem 0 .3rem}",
    ".mu-p{font-size:.9rem;line-height:1.5;color:var(--ink-2,#4f5963);margin:0}",
    ".mu-row{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.9rem}",
    ".mu-b{display:inline-flex;align-items:center;justify-content:center;gap:.45rem;min-height:42px;padding:.5rem .95rem;border-radius:6px;border:1px solid var(--line-2,#c7bea9);background:var(--card,#fbf9f3);color:var(--ink,#1e2630);font-family:var(--cond,sans-serif);font-weight:600;font-size:.9rem;letter-spacing:.08em;text-transform:uppercase;cursor:pointer}",
    ".mu-b:hover{border-color:var(--ink,#1e2630)}",
    ".mu-b.pri{background:var(--ink,#1e2630);border-color:var(--ink,#1e2630);color:#fff}",
    ".mu-b.pri:hover{background:#000}",
    ".mu-b svg{width:16px;height:16px}",
    ".mu-b:focus-visible,.mu-i:focus-visible,.mu-pill:focus-visible{outline:2px solid var(--teal,#2aa99c);outline-offset:2px}",
    ".mu-head{display:flex;align-items:center;justify-content:space-between;gap:.5rem}",
    ".mu-head>div{display:flex;gap:.1rem;margin-right:-.5rem}",
    ".mu-now{font-size:.92rem;line-height:1.4;font-weight:500;margin:.35rem 0 .7rem;min-height:2.6em;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}",
    ".mu-vid{position:fixed;left:0;bottom:0;width:2px;height:2px;opacity:0;pointer-events:none;overflow:hidden}",
    ".mu-vid iframe{width:200px;height:200px;border:0}",
    ".mu-ctl{display:flex;align-items:center;gap:.3rem;margin-top:.7rem}",
    ".mu-i{display:grid;place-items:center;width:40px;height:40px;border-radius:6px;border:1px solid transparent;background:none;color:var(--ink,#1e2630);cursor:pointer;flex:none}",
    ".mu-i:hover{border-color:var(--line-2,#c7bea9)}",
    ".mu-i svg{width:20px;height:20px}",
    ".mu-i.big{background:var(--ink,#1e2630);color:#fff}",
    ".mu-vol{flex:1;min-width:0;accent-color:var(--teal,#2aa99c);margin-left:.4rem}",
    ".mu-pill{display:flex;align-items:center;gap:.55rem;min-height:44px;padding:.5rem .95rem .5rem .8rem;border-radius:999px;border:1px solid var(--line-2,#c7bea9);background:var(--card,#fbf9f3);color:var(--ink,#1e2630);box-shadow:0 10px 24px -14px rgba(60,48,20,.5);font-family:var(--cond,sans-serif);font-weight:600;font-size:.86rem;letter-spacing:.1em;text-transform:uppercase;cursor:pointer}",
    ".mu-pill:hover{border-color:var(--ink,#1e2630)}",
    ".mu-pill svg{width:18px;height:18px;color:var(--teal-ink,#17675f)}",
    ".mu-eq{display:none;align-items:flex-end;gap:2px;height:14px}",
    ".mu-eq i{width:3px;background:var(--teal,#2aa99c);border-radius:1px;animation:mu-eq 1s ease-in-out infinite}",
    ".mu-eq i:nth-child(2){animation-delay:-.4s}.mu-eq i:nth-child(3){animation-delay:-.7s}",
    "@keyframes mu-eq{0%,100%{height:4px}50%{height:14px}}",
    ".mu.playing .mu-eq{display:flex}.mu.playing .mu-pill .mu-note{display:none}",
    ".mu-err{font-size:.85rem;color:var(--red,#d4513b);margin:.5rem 0 0}",
    "@media (prefers-reduced-motion:reduce){.mu-in,.mu-eq i{animation:none}}"
  ].join("\n");
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  var I = {
    note: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/></svg>',
    play: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>',
    pause: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="4.5" width="4" height="15" rx="1"/><rect x="14" y="4.5" width="4" height="15" rx="1"/></svg>',
    prev: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="4" y="5" width="2.5" height="14" rx="1"/><path d="M20 5v14L8 12z"/></svg>',
    next: '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="17.5" y="5" width="2.5" height="14" rx="1"/><path d="M4 5v14l12-7z"/></svg>',
    min: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 15l6-6 6 6"/></svg>',
    max: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>',
    x: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
  };

  var root = document.createElement("div");
  root.className = "mu";
  root.innerHTML =
    '<div class="mu-card mu-in" id="mu-ask" role="dialog" aria-labelledby="mu-ask-t" hidden>' +
      '<p class="mu-k">' + I.note + 'Background music</p>' +
      '<p class="mu-t" id="mu-ask-t">Play some retro music?</p>' +
      '<p class="mu-p">A classic retro playlist, shuffled, while you look around. YouTube only loads if you press play.</p>' +
      '<div class="mu-row"><button class="mu-b pri" type="button" data-mu="start">' + I.play + 'Play music</button><button class="mu-b" type="button" data-mu="no">No thanks</button></div>' +
    '</div>' +
    '<div class="mu-card mu-in" id="mu-player" role="region" aria-label="Music player" hidden>' +
      '<div class="mu-head"><p class="mu-k">' + I.note + 'Now playing</p>' +
        '<div><button class="mu-i" type="button" data-mu="mini" aria-label="Minimise player">' + I.max + '</button><button class="mu-i" type="button" data-mu="close" aria-label="Stop music and close">' + I.x + '</button></div></div>' +
      '<p class="mu-now" id="mu-now" aria-live="polite">Loading playlist...</p>' +
      '<div class="mu-ctl"><button class="mu-i" type="button" data-mu="prev" aria-label="Previous track">' + I.prev + '</button>' +
        '<button class="mu-i big" type="button" data-mu="toggle" aria-label="Pause">' + I.pause + '</button>' +
        '<button class="mu-i" type="button" data-mu="next" aria-label="Next track">' + I.next + '</button>' +
        '<input class="mu-vol" type="range" min="0" max="100" step="1" aria-label="Volume" id="mu-vol"></div>' +
      '<p class="mu-err" id="mu-err" hidden></p>' +
    '</div>' +
    '<div class="mu-vid" aria-hidden="true"><div id="mu-yt"></div></div>' +
    '<button class="mu-pill mu-in" id="mu-pill" type="button" hidden><span class="mu-note">' + I.note + '</span><span class="mu-eq" aria-hidden="true"><i></i><i></i><i></i></span><span id="mu-pill-t">Music</span></button>';
  document.body.appendChild(root);

  var $ = function (id) { return document.getElementById(id); };
  var ask = $("mu-ask"), card = $("mu-player"), pill = $("mu-pill"), now = $("mu-now"), vol = $("mu-vol"), err = $("mu-err");
  var tog = card.querySelector('[data-mu="toggle"]');
  var player = null, ready = false, playing = false, shuffled = false, vlm = START_VOLUME, fails = 0;

  /* Always shuffled: turn shuffle on and start from a random track once the playlist has loaded. */
  function shuffle() {
    var pl = player.getPlaylist && player.getPlaylist();
    if (!pl || !pl.length) return false;
    shuffled = true; player.setShuffle(true); player.setLoop(true);
    player.playVideoAt(Math.floor(Math.random() * pl.length));
    return true;
  }
  vol.value = vlm;
  if (FILES.length) ask.querySelector(".mu-p").textContent = "A classic retro playlist, shuffled, while you look around.";

  function show(el) { [ask, card, pill].forEach(function (x) { x.hidden = x !== el; }); }
  function setPlaying(p) {
    playing = p; root.classList.toggle("playing", p);
    tog.innerHTML = p ? I.pause : I.play; tog.setAttribute("aria-label", p ? "Pause" : "Play");
    $("mu-pill-t").textContent = p ? "Playing" : "Music";
    pill.setAttribute("aria-label", p ? "Music playing, open the player" : "Open background music");
  }

  function loadApi(cb) {
    if (window.YT && window.YT.Player) return cb();
    var prev = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = function () { if (prev) prev(); cb(); };
    var s = document.createElement("script"); s.src = "https://www.youtube.com/iframe_api"; s.async = true;
    s.onerror = function () { fail("Couldn't reach YouTube. Check your connection or try again later."); };
    document.head.appendChild(s);
  }
  function fail(msg) { err.textContent = msg; err.hidden = false; now.textContent = "Music unavailable"; setPlaying(false); }

  /* Own files: an HTML audio player with the same controls, shuffled, no YouTube at all. */
  function audioEngine(list) {
    var order = list.slice(), k = 0, a = new Audio();
    for (var i = order.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = order[i]; order[i] = order[j]; order[j] = t; }
    function name(src) { try { src = decodeURIComponent(src); } catch (e) {} return src.split("/").pop().replace(/\.[a-z0-9]+$/i, "").replace(/[_-]+/g, " "); }
    function load(n) { k = (n + order.length) % order.length; a.src = order[k]; now.textContent = name(order[k]); a.play().catch(function () { setPlaying(false); }); }
    a.addEventListener("playing", function () { fails = 0; err.hidden = true; setPlaying(true); });
    a.addEventListener("pause", function () { setPlaying(false); });
    a.addEventListener("ended", function () { load(k + 1); });
    a.addEventListener("error", function () {
      fails++;
      if (fails >= order.length) { fail("None of the music files could be played. Check that the names in music.js match the files in the music folder."); return; }
      load(k + 1);
    });
    return {
      playVideo: function () { if (!a.getAttribute("src")) load(0); else a.play().catch(function () {}); },
      pauseVideo: function () { a.pause(); },
      nextVideo: function () { load(k + 1); },
      previousVideo: function () { if (a.currentTime > 3) a.currentTime = 0; else load(k - 1); },
      stopVideo: function () { a.pause(); },
      setVolume: function (v) { a.volume = Math.max(0, Math.min(1, v / 100)); }
    };
  }

  function start() {
    setPref("on"); show(card);
    if (player && ready) { player.playVideo(); return; }
    if (FILES.length) { player = audioEngine(FILES); ready = true; player.setVolume(vlm); player.playVideo(); return; }
    loadApi(function () {
      player = new YT.Player("mu-yt", {
        host: "https://www.youtube-nocookie.com",
        playerVars: { listType: "playlist", list: LIST, autoplay: 1, playsinline: 1, rel: 0, loop: 1 },
        events: {
          onReady: function (e) { ready = true; e.target.setVolume(vlm); if (!shuffle()) e.target.playVideo(); },
          onStateChange: function (e) {
            if (!shuffled && (e.data === YT.PlayerState.PLAYING || e.data === YT.PlayerState.CUED || e.data === YT.PlayerState.BUFFERING) && shuffle()) return;
            if (e.data === YT.PlayerState.PLAYING) {
              fails = 0; err.hidden = true; setPlaying(true);
              var d = player.getVideoData && player.getVideoData();
              now.textContent = d && d.title ? d.title : "Retro playlist";
            } else if (e.data === YT.PlayerState.PAUSED || e.data === YT.PlayerState.ENDED) setPlaying(false);
          },
          onError: function (e) {
            fails++;
            if (fails > 3 || e.data === 2) { fail("This playlist couldn't be played. Check the link in music.js, and that the playlist is public or unlisted."); return; }
            player.nextVideo();
          }
        }
      });
    });
  }

  root.addEventListener("click", function (e) {
    var b = e.target.closest("[data-mu]"); if (!b) return;
    var a = b.getAttribute("data-mu");
    if (a === "start") start();
    else if (a === "no") { setPref("off"); show(pill); }
    else if (a === "toggle" && player && ready) { playing ? player.pauseVideo() : player.playVideo(); }
    else if (a === "next" && player && ready) player.nextVideo();
    else if (a === "prev" && player && ready) player.previousVideo();
    else if (a === "mini") { show(pill); pill.focus(); }
    else if (a === "close") { if (player && ready) player.stopVideo(); setPlaying(false); setPref("off"); show(pill); }
  });
  pill.addEventListener("click", function () {
    if (player && ready) { show(card); return; }
    show(ask);
  });
  vol.addEventListener("input", function () { vlm = +vol.value; if (player && ready) player.setVolume(vlm); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !ask.hidden) { setPref("off"); show(pill); }
  });

  /* First visit: ask once, after the page has settled. Later visits: just the small button. */
  if (getPref() === "off") show(pill);
  else setTimeout(function () {
    if (getPref() === "on") $("mu-ask-t").textContent = "Pick the music back up?";
    show(ask);
  }, 1500);
})();
