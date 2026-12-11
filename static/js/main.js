(function () {
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  // Mobile menu.
  var toggle = document.querySelector(".nav__toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    var setOpen = function (open) {
      links.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.textContent = open ? "Close" : "Menu";
    };
    toggle.addEventListener("click", function () { setOpen(!links.classList.contains("is-open")); });
    links.addEventListener("click", function (e) { if (e.target.tagName === "A") setOpen(false); });
  }

  // Scroll progress bar.
  var bar = document.querySelector(".progress");
  if (bar) {
    var ticking = false;
    var update = function () {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.setProperty("--p", max > 0 ? Math.min(1, window.scrollY / max) : 0);
      ticking = false;
    };
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  // Number each item in a [data-stagger] list so they enter one after another.
  document.querySelectorAll("[data-stagger]").forEach(function (list) {
    Array.prototype.forEach.call(list.children, function (child, i) {
      child.style.setProperty("--i", i);
    });
  });

  // Count numbers up from zero.
  var countUp = function (el) {
    var end = parseInt(el.dataset.count, 10) || 0;
    if (reduceMotion || end === 0) return;
    var start = performance.now(), duration = 900;
    var step = function (now) {
      var t = Math.min(1, (now - start) / duration);
      el.textContent = Math.round(end * (1 - Math.pow(1 - t, 3)));
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  // Fade sections in as they scroll into view.
  var reveals = document.querySelectorAll(".reveal");
  var show = function (el) {
    el.classList.add("is-in");
    el.querySelectorAll("[data-count]").forEach(countUp);
    // Once the entrance has played, drop the stagger delay so hovers respond at once.
    setTimeout(function () {
      el.querySelectorAll("[data-stagger]").forEach(function (l) { l.classList.add("is-settled"); });
    }, 1600);
  };
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { show(entry.target); io.unobserve(entry.target); }
      });
    }, { rootMargin: "0px 0px -10% 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(show);
  }

  // Highlight the nav link of the section on screen.
  var navLinks = document.querySelectorAll(".nav__links a");
  var sections = document.querySelectorAll("main section[id]");
  if ("IntersectionObserver" in window && navLinks.length && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        navLinks.forEach(function (a) {
          a.classList.toggle("is-active", a.hash === "#" + entry.target.id);
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach(function (s) { spy.observe(s); });
  }

  if (finePointer && !reduceMotion) {
    // Hero glow leans toward the cursor.
    var hero = document.querySelector(".hero");
    if (hero) {
      hero.addEventListener("pointermove", function (e) {
        var r = hero.getBoundingClientRect();
        hero.style.setProperty("--mx", (e.clientX - r.left) + "px");
        hero.style.setProperty("--my", (e.clientY - r.top) + "px");
      });
      hero.addEventListener("pointerleave", function () {
        hero.style.removeProperty("--mx");
        hero.style.removeProperty("--my");
      });
    }

    // Profile photo tilts toward the cursor; the photo shifts the other way and a light follows.
    var avatar = document.querySelector(".hero .avatar");
    var photo = avatar && avatar.querySelector(".avatar__photo");
    if (photo) {
      avatar.addEventListener("pointermove", function (e) {
        var r = photo.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        photo.style.setProperty("--tilt-x", (y * -26).toFixed(1) + "deg");
        photo.style.setProperty("--tilt-y", (x * 26).toFixed(1) + "deg");
        photo.style.setProperty("--shift-x", (x * -10).toFixed(1) + "px");
        photo.style.setProperty("--shift-y", (y * -10).toFixed(1) + "px");
        photo.style.setProperty("--light-x", Math.round(x * 100 + 50) + "%");
        photo.style.setProperty("--light-y", Math.round(y * 100 + 50) + "%");
        avatar.classList.add("is-tilting");
      });
      avatar.addEventListener("pointerleave", function () {
        avatar.classList.remove("is-tilting");
        ["--tilt-x", "--tilt-y", "--shift-x", "--shift-y"].forEach(function (p) { photo.style.removeProperty(p); });
      });
    }

    // Spotlight that follows the cursor on project cards.
    document.querySelectorAll(".card").forEach(function (card) {
      card.addEventListener("pointermove", function (e) {
        var r = card.getBoundingClientRect();
        card.style.setProperty("--x", (e.clientX - r.left) + "px");
        card.style.setProperty("--y", (e.clientY - r.top) + "px");
      });
    });
  }

  // "Download PDF" opens the print dialog; print styles show only the CV.
  document.querySelectorAll("[data-print]").forEach(function (btn) {
    btn.addEventListener("click", function () { window.print(); });
  });

  // Copy email.
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(btn.dataset.copy).then(function () {
        btn.textContent = "Copied";
        setTimeout(function () { btn.textContent = "Copy"; }, 1600);
      }, function () {});
    });
  });
})();
