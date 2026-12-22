/* ============================================================
   Daulet Niyazov — portfolio
   No dependencies. Everything degrades to a readable page.
   ============================================================ */

(function () {
  "use strict";

  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var root = document.documentElement;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- 1. Scroll reveal ---------- */

  var revealables = $$("[data-reveal]");
  if (reduced || !("IntersectionObserver" in window)) {
    revealables.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    var revealIO = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("is-in");
            revealIO.unobserve(e.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    revealables.forEach(function (el) { revealIO.observe(el); });
  }

  /* ---------- 2. Reading progress ---------- */

  var progress = $("[data-progress]");
  var ticking = false;

  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      if (progress) {
        var max = document.documentElement.scrollHeight - window.innerHeight;
        var p = max > 0 ? Math.min(1, window.scrollY / max) : 0;
        progress.style.transform = "scaleX(" + p + ")";
      }
      ticking = false;
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- 3. Accent tuning + dark masthead ----------
     Each theater carries its own --accent / --ground on the element.
     The page chrome adopts whichever theater currently owns the
     top of the viewport, and falls back to the paper defaults. */

  var mast = $("[data-mast]");
  var theaters = $$("[data-theater]");
  var paper = {
    accent: "#d4421f",
    accentInk: "#b63517",
    accentSoft: "rgba(212, 66, 31, 0.1)",
    ground: "#121210"
  };

  function readVar(el, name) {
    return getComputedStyle(el).getPropertyValue(name).trim();
  }

  function applyTheme(el) {
    if (el) {
      var a = readVar(el, "--accent");
      root.style.setProperty("--accent", a);
      root.style.setProperty("--accent-ink", a);
      root.style.setProperty("--accent-soft", "color-mix(in srgb, " + a + " 16%, transparent)");
      root.style.setProperty("--ground", readVar(el, "--ground"));
      if (mast) mast.classList.add("is-dark");
    } else {
      root.style.setProperty("--accent", paper.accent);
      root.style.setProperty("--accent-ink", paper.accentInk);
      root.style.setProperty("--accent-soft", paper.accentSoft);
      root.style.setProperty("--ground", paper.ground);
      if (mast) mast.classList.remove("is-dark");
    }
  }

  var activeTheater = null;

  function syncTheme() {
    // The theater covering the masthead strip wins.
    var probe = 80;
    var hit = null;
    for (var i = 0; i < theaters.length; i++) {
      var r = theaters[i].getBoundingClientRect();
      if (r.top <= probe && r.bottom > probe) { hit = theaters[i]; break; }
    }
    if (hit !== activeTheater) {
      activeTheater = hit;
      applyTheme(hit);
    }
  }

  if (theaters.length) {
    window.addEventListener("scroll", function () {
      requestAnimationFrame(syncTheme);
    }, { passive: true });
    window.addEventListener("resize", syncTheme, { passive: true });
    // A hash jump on load scrolls before the listener can help, so re-check.
    window.addEventListener("load", syncTheme);
    window.addEventListener("hashchange", function () { setTimeout(syncTheme, 60); });
    setTimeout(syncTheme, 80);
    syncTheme();
  }

  /* ---------- 4. Current section in the nav ---------- */

  var navLinks = $$("[data-navlink]");
  if (navLinks.length && "IntersectionObserver" in window) {
    var targets = navLinks
      .map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); })
      .filter(Boolean);

    var navIO = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          navLinks.forEach(function (a) {
            a.classList.toggle("is-current", a.getAttribute("href") === "#" + e.target.id);
          });
        });
      },
      { rootMargin: "-45% 0px -50% 0px" }
    );
    targets.forEach(function (t) { navIO.observe(t); });
  }

  /* ---------- 5. Reel — beats drive the device screen ---------- */

  $$("[data-reel]").forEach(function (reel) {
    var beats = $$(".beat", reel);
    var stage = $("[data-stage]", reel);
    var frames = stage ? $$("[data-i]", stage) : [];
    if (!beats.length) return;

    function show(index) {
      if (!frames.length) return;
      frames.forEach(function (f) {
        var on = f.getAttribute("data-i") === index;
        f.classList.toggle("is-on", on);
        if (f.tagName === "VIDEO") {
          if (on) { var pr = f.play(); if (pr && pr.catch) pr.catch(function () {}); }
          else { f.pause(); }
        }
      });
    }

    function setLive(beat) {
      beats.forEach(function (b) { b.classList.toggle("is-live", b === beat); });
      var shot = beat.getAttribute("data-shot");
      if (shot) show(shot);
    }

    if (!("IntersectionObserver" in window)) {
      beats.forEach(function (b) { b.classList.add("is-live"); });
      return;
    }

    var beatIO = new IntersectionObserver(
      function (entries) {
        // Pick the entry closest to the middle of the viewport.
        var best = null;
        var bestDist = Infinity;
        beats.forEach(function (b) {
          var r = b.getBoundingClientRect();
          var d = Math.abs(r.top + r.height / 2 - window.innerHeight / 2);
          if (r.bottom > 0 && r.top < window.innerHeight && d < bestDist) {
            bestDist = d;
            best = b;
          }
        });
        if (best) setLive(best);
        void entries;
      },
      { threshold: [0, 0.25, 0.5, 0.75, 1], rootMargin: "-10% 0px -10% 0px" }
    );
    beats.forEach(function (b) { beatIO.observe(b); });
    setLive(beats[0]);
  });

  /* ---------- 6. Play videos only while they are on screen ---------- */

  var lazyVideos = $$("video[data-autoplay-in-view]");
  if (lazyVideos.length && "IntersectionObserver" in window) {
    var vidIO = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          var v = e.target;
          if (e.isIntersecting) {
            if (v.preload === "none") v.preload = "auto";
            var pr = v.play();
            if (pr && pr.catch) pr.catch(function () {});
          } else {
            v.pause();
          }
        });
      },
      { threshold: 0.25 }
    );
    lazyVideos.forEach(function (v) { vidIO.observe(v); });
  }

  /* ---------- 7. Lightbox ---------- */

  var lb = $("[data-lb]");
  var lbImg = $("[data-lb-img]");
  var lbBlank = lbImg ? lbImg.getAttribute("src") : null;

  if (lb && lbImg && typeof lb.showModal === "function") {
    document.addEventListener("click", function (ev) {
      var trigger = ev.target.closest("[data-lightbox]");
      if (trigger) {
        var src = trigger.getAttribute("data-lightbox");
        var inner = trigger.querySelector("img");
        lbImg.src = src;
        lbImg.alt = inner ? inner.alt : "";
        lb.showModal();
        return;
      }
      if (ev.target.closest("[data-lb-close]") || ev.target === lb) lb.close();
    });

    lb.addEventListener("close", function () {
      // Drop the big image but keep a valid src: an <img> with none is invalid.
      if (lbBlank) lbImg.src = lbBlank;
      else lbImg.removeAttribute("src");
      lbImg.alt = "";
    });
  }

  /* ---------- 8. Only one index row open at a time ---------- */

  var rows = $$(".idx");
  rows.forEach(function (row) {
    row.addEventListener("toggle", function () {
      if (!row.open) return;
      rows.forEach(function (other) {
        if (other !== row) other.open = false;
      });
    });
  });

  /* ---------- 9. Hero device parallax ---------- */

  var heroDevice = $(".hero__device");
  if (heroDevice && !reduced && window.matchMedia("(min-width: 1000px)").matches) {
    var raf = false;
    window.addEventListener("scroll", function () {
      if (raf) return;
      raf = true;
      requestAnimationFrame(function () {
        var y = Math.min(window.scrollY, 700);
        heroDevice.style.transform = "translate3d(0," + (y * -0.07).toFixed(2) + "px,0)";
        raf = false;
      });
    }, { passive: true });
  }
})();
