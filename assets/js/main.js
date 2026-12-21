/* ==========================================================================
   Klopem — site behaviour
   --------------------------------------------------------------------------
   You normally don't need to edit this file.
     - Availability numbers:  assets/js/availability.js
     - Footer settings:       assets/js/footer-config.js
     - Contact form settings: the <form> in contact.html and en/contact.html
   Every feature here is optional: without JavaScript the site still works
   (the menu shows as links, the form posts directly, the email link works).
   ========================================================================== */

(function () {
  "use strict";

  var lang = (document.documentElement.lang || "nl").slice(0, 2) === "en" ? "en" : "nl";

  var T = {
    nl: {
      locale: "nl-NL",
      label: { open: "Beschikbaar", limited: "Bijna vol", full: "Vol" },
      status: {
        open: "Er is plek voor je project. Nieuwe opdrachten kunnen direct starten.",
        limitedOne: "Nog maar 1 plek vrij. Wacht niet te lang.",
        limitedMany: "Nog {n} plekken vrij. Wacht niet te lang.",
        full: "Alle plekken zijn bezet, maar je kunt nu al boeken voor later.",
        fullNext: " Naar verwachting is er weer plek vanaf {date}.",
        fullUnknown: " Neem contact op voor een inschatting van wanneer ik weer plek heb.",
      },
      waitlist: "Ik zit op dit moment vol. Je aanvraag komt op de wachtlijst",
      waitlistNext: ". Naar verwachting kan ik starten vanaf {date}.",
      waitlistUnknown: ". Ik laat je binnen een dag weten wanneer ik kan starten.",
      required: "Vul dit veld in.",
      choose: "Kies een optie.",
      email: "Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl.",
      sending: "Bezig met versturen…",
      success: "Bedankt, je bericht is verstuurd! Ik reageer zo snel mogelijk, altijd binnen een dag.",
      error: "Je bericht kon niet worden verstuurd. Controleer je internetverbinding en probeer het opnieuw, of mail me direct: ",
      notConfigured: "Het formulier is nog niet gekoppeld aan een verzendservice. Je kunt je bericht wel via je eigen e-mailprogramma sturen: ",
      openMail: "open een e-mail met je bericht",
      mailSubject: "Aanvraag via de website",
      detail: "Melding van de verzendservice: ",
      plans: { basic: "Basis", standard: "Standaard", complete: "Compleet" },
      planMessage: "Ik heb interesse in het onderhoudspakket {plan}. Mijn website is: ",
      copied: "Gekopieerd!",
      copyFailed: "Kopiëren lukte niet. Selecteer het adres en kopieer het zelf.",
      shown: "{n} getoond",
    },
    en: {
      locale: "en-GB",
      label: { open: "Available", limited: "Almost full", full: "Full" },
      status: {
        open: "There's room for your project. New work can start right away.",
        limitedOne: "Only 1 spot left. Don't wait too long.",
        limitedMany: "Only {n} spots left. Don't wait too long.",
        full: "All spots are taken, but you can already book for later.",
        fullNext: " I expect to have room again from {date}.",
        fullUnknown: " Get in touch for an estimate of when I'll have room.",
      },
      waitlist: "I'm fully booked right now. Your request goes on the waiting list",
      waitlistNext: ". I expect to be able to start from {date}.",
      waitlistUnknown: ". I'll let you know within a day when I can start.",
      required: "Please fill in this field.",
      choose: "Please choose an option.",
      email: "Enter a valid email address, for example name@example.com.",
      sending: "Sending…",
      success: "Thank you, your message has been sent! I reply as fast as I can, always within a day.",
      error: "Your message could not be sent. Check your internet connection and try again, or email me directly: ",
      notConfigured: "The form isn't connected to a sending service yet. You can still send your message from your own email app: ",
      openMail: "open an email with your message",
      mailSubject: "Enquiry via the website",
      detail: "Message from the sending service: ",
      plans: { basic: "Basic", standard: "Standard", complete: "Complete" },
      planMessage: "I'm interested in the {plan} maintenance plan. My website is: ",
      copied: "Copied!",
      copyFailed: "Copying didn't work. Select the address and copy it yourself.",
      shown: "{n} shown",
    },
  }[lang];

  function fill(str, values) {
    return str.replace(/\{(\w+)\}/g, function (_, key) {
      return values[key] != null ? values[key] : "";
    });
  }

  function formatDate(iso) {
    if (!iso || !/^\d{4}-\d{2}-\d{2}$/.test(iso)) return "";
    var d = new Date(iso + "T12:00:00");
    if (isNaN(d.getTime())) return "";
    try {
      return new Intl.DateTimeFormat(T.locale, { day: "numeric", month: "long", year: "numeric" }).format(d);
    } catch (e) {
      return iso;
    }
  }

  // Builds a heading whose words slide up one by one (same HTML as tools/build.py).
  // *Stars* around words make them red.
  function setSplitText(el, text) {
    if (!el) return;
    el.textContent = "";
    var plain = document.createElement("span");
    plain.className = "visually-hidden";
    plain.textContent = text.replace(/\*/g, "");
    var wrap = document.createElement("span");
    wrap.className = "split";
    wrap.setAttribute("aria-hidden", "true");
    var accent = false;
    var count = 0;
    text.split(/\s+/).forEach(function (word) {
      if (word.charAt(0) === "*") {
        accent = true;
        word = word.slice(1);
      }
      var end = word.slice(-1) === "*";
      if (end) word = word.slice(0, -1);
      if (word) {
        var w = document.createElement("span");
        w.className = "w" + (accent ? " accent" : "");
        var inner = document.createElement("span");
        inner.textContent = word;
        w.appendChild(inner);
        if (count++) wrap.appendChild(document.createTextNode(" "));
        wrap.appendChild(w);
      }
      if (end) accent = false;
    });
    el.appendChild(plain);
    el.appendChild(wrap);
  }

  /* ---------- Sticky header border ---------- */
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 8);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    var setOpen = function (open) {
      toggle.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("is-open", open);
    };
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setOpen(false);
    });
    // Close the menu when the screen gets wide enough for the full menu.
    // (Older iPhones/iPads only know addListener, so support both.)
    var wide = window.matchMedia("(min-width: 861px)");
    var onWide = function (mq) {
      if (mq.matches) setOpen(false);
    };
    if (wide.addEventListener) wide.addEventListener("change", onWide);
    else if (wide.addListener) wide.addListener(onWide);
  }

  /* ---------- Availability board ---------- */
  var cfg = window.KLOPEM_AVAILABILITY;
  var availability = null;

  // Number() also accepts values typed with quotes by mistake, like "10".
  if (cfg && Number(cfg.maxClients) > 0) {
    var max = Math.round(Number(cfg.maxClients));
    var active = Math.min(Math.max(Math.round(Number(cfg.activeClients) || 0), 0), max);
    var free = max - active;
    var limitedAt = Math.max(1, Math.round(max * 0.3));
    var state = free === 0 ? "full" : free <= limitedAt ? "limited" : "open";
    var next = formatDate(cfg.nextOpening);

    var statusText;
    if (state === "open") statusText = T.status.open;
    else if (state === "limited") statusText = free === 1 ? T.status.limitedOne : fill(T.status.limitedMany, { n: free });
    else statusText = T.status.full + (next ? fill(T.status.fullNext, { date: next }) : T.status.fullUnknown);

    availability = { max: max, active: active, free: free, state: state, next: next };

    // "10 clients at a time" in the numbers row follows maxClients.
    document.querySelectorAll("[data-av-max-count]").forEach(function (el) {
      el.setAttribute("data-count", max);
      el.textContent = max;
    });

    document.querySelectorAll("[data-availability]").forEach(function (board) {
      var set = function (sel, text) {
        var el = board.querySelector(sel);
        if (el) el.textContent = text;
      };
      board.setAttribute("data-state", state);
      set("[data-av-active]", active);
      set("[data-av-max]", max);
      set("[data-av-label]", T.label[state]);
      set("[data-av-status]", statusText);
      set("[data-av-free]", free);
      set("[data-av-updated]", formatDate(cfg.lastUpdated) || "");

      var nextWrap = board.querySelector("[data-av-next-wrap]");
      if (nextWrap) {
        nextWrap.hidden = !(state === "full" && next);
        set("[data-av-next]", next);
      }
      var updatedWrap = board.querySelector("[data-av-updated-wrap]");
      if (updatedWrap) updatedWrap.hidden = !formatDate(cfg.lastUpdated);

      var slots = board.querySelector("[data-av-slots]");
      if (slots) {
        slots.innerHTML = "";
        slots.style.gridTemplateColumns = "repeat(" + Math.min(max, 10) + ", 1fr)";
        for (var i = 0; i < max; i++) {
          var li = document.createElement("li");
          li.className = "slot" + (i < active ? " is-taken" : "");
          li.style.setProperty("--i", i);
          slots.appendChild(li);
        }
        slots.classList.add("is-animating");
      }
    });
  }

  /* ---------- Portfolio filter ---------- */
  var filterBar = document.querySelector("[data-filters]");
  if (filterBar) {
    var projects = document.querySelectorAll("[data-category]");
    var live = document.querySelector("[data-filter-status]");
    filterBar.addEventListener("click", function (e) {
      var btn = e.target.closest("[data-filter]");
      if (!btn) return;
      var value = btn.getAttribute("data-filter");
      filterBar.querySelectorAll("[data-filter]").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b === btn));
      });
      var count = 0;
      projects.forEach(function (card) {
        var cats = card.getAttribute("data-category").split(/\s+/);
        var show = value === "all" || cats.indexOf(value) !== -1 || cats.indexOf("always") !== -1;
        card.hidden = !show;
        if (show && cats.indexOf("always") === -1) count++;
      });
      if (live) live.textContent = fill(T.shown, { n: count });
    });
  }

  /* ---------- Copy email button ---------- */
  document.querySelectorAll("[data-copy-email]").forEach(function (btn) {
    if (!navigator.clipboard || !window.isSecureContext) return;
    btn.hidden = false;
    var label = btn.querySelector("[data-copy-label]");
    var original = label ? label.textContent : "";
    var live = document.querySelector("[data-copy-status]");
    btn.addEventListener("click", function () {
      navigator.clipboard.writeText(btn.getAttribute("data-copy-email")).then(
        function () {
          if (label) label.textContent = T.copied;
          if (live) live.textContent = T.copied;
          setTimeout(function () {
            if (label) label.textContent = original;
          }, 2200);
        },
        function () {
          if (live) live.textContent = T.copyFailed;
        }
      );
    });
  });

  /* ---------- Contact form ---------- */
  var form = document.querySelector("[data-contact-form]");
  if (form) {
    var fallbackEmail = form.getAttribute("data-email") || "";
    var statusBox = form.querySelector("[data-form-status]");
    var submitBtn = form.querySelector("[type=submit]");
    var submitLabel = submitBtn ? submitBtn.querySelector("[data-submit-label]") || submitBtn : null;
    var submitText = submitLabel ? submitLabel.textContent : "";
    var avField = form.querySelector("[name=availability]");
    var waitlist = form.querySelector("[data-av-waitlist]");

    form.setAttribute("novalidate", "");

    // Pre-select a service from the link, e.g. contact.html?dienst=website
    var params = new URLSearchParams(window.location.search);
    var wanted = params.get("dienst") || params.get("service");
    var serviceSelect = form.querySelector("[name=service]");
    if (wanted && serviceSelect) {
      for (var o = 0; o < serviceSelect.options.length; o++) {
        if (serviceSelect.options[o].value === wanted) serviceSelect.value = wanted;
      }
    }

    // Coming from a maintenance plan button, e.g. contact.html?dienst=maintenance&pakket=standard
    var plan = params.get("pakket") || params.get("plan");
    var messageField = form.querySelector("[name=message]");
    if (plan && T.plans.hasOwnProperty(plan) && messageField && !messageField.value) {
      messageField.value = fill(T.planMessage, { plan: T.plans[plan] });
    }

    if (availability) {
      if (avField) avField.defaultValue = availability.active + "/" + availability.max + " (" + availability.state + ")";
      if (waitlist && availability.state === "full") {
        waitlist.textContent =
          T.waitlist + (availability.next ? fill(T.waitlistNext, { date: availability.next }) : T.waitlistUnknown);
        waitlist.hidden = false;
      }
    }

    var showStatus = function (type, message, link, detail) {
      statusBox.innerHTML = "";
      statusBox.setAttribute("data-type", type);
      statusBox.appendChild(document.createTextNode(message));
      if (link) {
        var a = document.createElement("a");
        a.href = link.href;
        a.textContent = link.text;
        a.className = "text-link";
        statusBox.appendChild(a);
        statusBox.appendChild(document.createTextNode("."));
      }
      if (detail) {
        var small = document.createElement("span");
        small.className = "form-status-detail";
        small.textContent = T.detail + detail;
        statusBox.appendChild(small);
      }
      statusBox.focus();
    };

    // Back from a normal (non-JavaScript) form post: show the thank-you message.
    var SENT_PARAM = lang === "en" ? "sent" : "verzonden";
    if (params.get(SENT_PARAM) === "1") {
      showStatus("success", T.success);
      // Tidy the address, so refreshing the page doesn't show the message again.
      if (window.history && history.replaceState) {
        var clean = new URL(window.location.href);
        clean.searchParams.delete(SENT_PARAM);
        history.replaceState(null, "", clean.pathname + clean.search + clean.hash);
      }
    }

    // Plan B: a normal form post. The browser leaves the page, sends the form
    // to the sending service and comes back here with ?verzonden=1 / ?sent=1.
    var nativeSubmit = function () {
      var redirect = form.querySelector("[name=redirect]");
      if (!redirect) {
        redirect = document.createElement("input");
        redirect.type = "hidden";
        redirect.name = "redirect";
        form.appendChild(redirect);
      }
      var back = new URL(window.location.href);
      back.search = "?" + SENT_PARAM + "=1";
      back.hash = "";
      redirect.value = back.toString();
      HTMLFormElement.prototype.submit.call(form);
    };

    var errorFor = function (field) {
      var v = field.value.trim();
      if (field.required && !v) return field.tagName === "SELECT" ? T.choose : T.required;
      if (field.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return T.email;
      return "";
    };

    var setError = function (field, message) {
      var box = document.getElementById(field.id + "-error");
      if (box) box.textContent = message;
      if (message) field.setAttribute("aria-invalid", "true");
      else field.removeAttribute("aria-invalid");
    };

    var fields = form.querySelectorAll("input[required], select[required], textarea[required]");
    fields.forEach(function (field) {
      field.addEventListener("input", function () {
        if (field.getAttribute("aria-invalid") === "true") setError(field, errorFor(field));
      });
      field.addEventListener("blur", function () {
        if (field.value.trim()) setError(field, errorFor(field));
      });
    });

    var mailtoFromForm = function () {
      var data = new FormData(form);
      var lines = [];
      ["name", "email", "company", "service", "start", "language"].forEach(function (key) {
        var val = (data.get(key) || "").toString().trim();
        if (val) lines.push(key + ": " + val);
      });
      lines.push("", (data.get("message") || "").toString());
      return (
        "mailto:" + fallbackEmail +
        "?subject=" + encodeURIComponent(T.mailSubject) +
        "&body=" + encodeURIComponent(lines.join("\n"))
      );
    };

    form.addEventListener("submit", function (e) {
      e.preventDefault();

      var firstInvalid = null;
      fields.forEach(function (field) {
        var msg = errorFor(field);
        setError(field, msg);
        if (msg && !firstInvalid) firstInvalid = field;
      });
      if (firstInvalid) {
        firstInvalid.focus();
        return;
      }

      // Spam trap: real visitors never see or tick this box.
      var trap = form.querySelector("[name=botcheck]");
      if (trap && trap.checked) {
        form.reset();
        showStatus("success", T.success);
        return;
      }

      var key = form.querySelector("[name=access_key]");
      if (key && /YOUR_ACCESS_KEY/i.test(key.value)) {
        showStatus("info", T.notConfigured, { href: mailtoFromForm(), text: T.openMail });
        return;
      }

      submitBtn.disabled = true;
      submitLabel.textContent = T.sending;

      // Sent as ordinary form data with no custom headers, so the browser
      // doesn't need an extra permission check (a "preflight") first.
      fetch(form.action, {
        method: "POST",
        headers: { Accept: "application/json" },
        body: new FormData(form),
      })
        .then(function (res) {
          return res
            .json()
            .catch(function () {
              return {};
            })
            .then(function (json) {
              if (!res.ok || json.success === false) {
                var err = new Error(json.message || "HTTP " + res.status);
                err.fromService = true;
                throw err;
              }
            });
        })
        .then(function () {
          form.reset();
          showStatus("success", T.success);
        })
        .catch(function (err) {
          if (!err.fromService) {
            // The browser couldn't reach the service (blocked or offline):
            // try a normal form post instead of giving up.
            nativeSubmit();
            return;
          }
          showStatus("error", T.error, { href: "mailto:" + fallbackEmail, text: fallbackEmail }, err.message);
        })
        .then(function () {
          submitBtn.disabled = false;
          submitLabel.textContent = submitText;
        });
    });
  }

  /* ---------- Footer settings (assets/js/footer-config.js) ---------- */
  var footerCfg = window.KLOPEM_FOOTER;
  var footerEl = document.querySelector("[data-footer]");
  if (footerEl && footerCfg && typeof footerCfg === "object") {
    var onOff = function (value, standard) {
      return typeof value === "boolean" ? value : standard;
    };
    var showPart = function (name, on) {
      var el = footerEl.querySelector('[data-footer-part="' + name + '"]');
      if (el) el.hidden = !on;
    };
    var contactOn = onOff(footerCfg.contactBlock, true);
    var availabilityOn = onOff(footerCfg.availability, true);
    // The contact page already shows both, so the footer repeats them only when asked.
    if (document.body.getAttribute("data-page") === "contact" && !onOff(footerCfg.contactBlockOnContactPage, false)) {
      contactOn = false;
      availabilityOn = false;
    }
    showPart("contact", contactOn);
    showPart("availability", availabilityOn);
    var footerTop = footerEl.querySelector("[data-footer-top]");
    if (footerTop) footerTop.hidden = !(contactOn || availabilityOn);
    showPart("links", onOff(footerCfg.links, true));
    showPart("legal", onOff(footerCfg.legal, false));
    if (footerCfg.layout === "wide" || footerCfg.layout === "centered") {
      footerEl.setAttribute("data-layout", footerCfg.layout);
    }

    var texts = footerCfg.texts && footerCfg.texts[lang];
    var textOf = function (key) {
      return texts && typeof texts[key] === "string" ? texts[key].trim() : "";
    };
    if (textOf("title")) setSplitText(footerEl.querySelector("[data-footer-title]"), textOf("title"));
    var footText = footerEl.querySelector("[data-footer-text]");
    if (footText && textOf("text")) footText.textContent = textOf("text");
    var footButton = footerEl.querySelector("[data-footer-button]");
    if (footButton && textOf("button")) footButton.textContent = textOf("button");

    var kvk = String(footerCfg.kvkNumber || "").replace(/\s+/g, "");
    var kvkWrap = footerEl.querySelector("[data-footer-kvk]");
    var kvkNumber = footerEl.querySelector("[data-footer-kvk-number]");
    if (/^\d{8}$/.test(kvk) && kvkWrap && kvkNumber) {
      kvkNumber.textContent = kvk;
      kvkWrap.hidden = false;
    }

    var extraList = footerEl.querySelector("[data-footer-extra]");
    if (extraList && Array.isArray(footerCfg.extraLinks)) {
      footerCfg.extraLinks.forEach(function (link) {
        if (!link || typeof link.label !== "string" || typeof link.url !== "string") return;
        var url = link.url.trim();
        // Only normal web, email and phone links: never scripts.
        if (!/^(https:\/\/|mailto:|tel:)/i.test(url)) return;
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = url;
        a.textContent = link.label;
        if (/^https:/i.test(url)) a.rel = "noopener";
        li.appendChild(a);
        extraList.appendChild(li);
      });
    }
  }

  /* ---------- Mouse spotlight on cards (computers only) ---------- */
  if (window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    document.addEventListener(
      "pointermove",
      function (e) {
        var card = e.target && e.target.closest ? e.target.closest(".spot") : null;
        if (!card) return;
        var r = card.getBoundingClientRect();
        card.style.setProperty("--mx", Math.round(e.clientX - r.left) + "px");
        card.style.setProperty("--my", Math.round(e.clientY - r.top) + "px");
      },
      { passive: true }
    );
  }

  /* ---------- Motion ----------
     The small script in each page's <head> adds "motion" to <html> when
     animations may run (no "reduce motion" setting, modern browser). If this
     file doesn't load, that script removes it again after 3 seconds, so no
     text can stay hidden. */
  var root = document.documentElement;
  if (root.classList.contains("motion")) {
    if (!("IntersectionObserver" in window) || !window.requestAnimationFrame) {
      root.classList.remove("motion");
    } else {
      window.KLOPEM_MOTION = true;
      setupMotion();
    }
  }

  function setupMotion() {
    // Numbers that count up from 0
    var countUp = function (el) {
      var target = parseInt(el.getAttribute("data-count"), 10);
      if (!(target > 0)) return;
      var duration = Math.min(1700, 700 + target * 4);
      var start = null;
      el.textContent = "0";
      var step = function (now) {
        if (start === null) start = now;
        var p = Math.min((now - start) / duration, 1);
        el.textContent = String(Math.round(target * (1 - Math.pow(1 - p, 3))));
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };

    // Slide and fade in when scrolled into view (once)
    var revealObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-in");
          revealObserver.unobserve(entry.target);
          entry.target.querySelectorAll("[data-count]").forEach(countUp);
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0 }
    );
    document.querySelectorAll("[data-reveal], [data-reveal-group], [data-split]").forEach(function (el) {
      revealObserver.observe(el);
    });

    // Work that follows the scroll position, only while that part is on screen
    var tasks = [];
    var ticking = false;
    var runTasks = function () {
      ticking = false;
      tasks.forEach(function (task) {
        if (task.on) task.fn();
      });
    };
    var schedule = function () {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(runTasks);
      }
    };
    var onScreen = function (el, fn) {
      var task = { fn: fn, on: false };
      tasks.push(task);
      new IntersectionObserver(
        function (entries) {
          task.on = entries[0].isIntersecting;
          if (task.on) schedule();
        },
        { rootMargin: "25% 0px 25% 0px" }
      ).observe(el);
      fn();
    };
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule);
    var clamp = function (v) {
      return v < 0 ? 0 : v > 1 ? 1 : v;
    };

    // Services showcase: the card nearest the middle of the screen is "in focus"
    var showcase = document.querySelector("[data-showcase]");
    if (showcase) {
      var cards = showcase.querySelectorAll("[data-showcase-card]");
      var navItems = showcase.querySelectorAll(".showcase-nav li");
      var cardList = showcase.querySelector(".showcase-cards");
      var activeCard = -1;
      onScreen(showcase, function () {
        var vh = window.innerHeight;
        var middle = vh / 2;
        var best = 0;
        var bestFocus = -1;
        cards.forEach(function (card, i) {
          var r = card.getBoundingClientRect();
          var focus = 1 - clamp(Math.abs(r.top + r.height / 2 - middle) / (vh * 0.7));
          card.style.setProperty("--f", focus.toFixed(3));
          if (focus > bestFocus) {
            bestFocus = focus;
            best = i;
          }
        });
        if (best !== activeCard) {
          navItems.forEach(function (li, i) {
            li.classList.toggle("is-active", i === best);
          });
          activeCard = best;
        }
        if (cardList) {
          var lr = cardList.getBoundingClientRect();
          showcase.style.setProperty("--p", clamp((middle - lr.top) / lr.height).toFixed(3));
        }
      });
    }

    // Process: the line fills in and each step lights up as you scroll
    var process = document.querySelector("[data-process]");
    if (process) {
      var steps = process.querySelectorAll(".steps li");
      onScreen(process, function () {
        // Fills while the top of the steps moves from 85% to 30% of the screen height.
        var vh = window.innerHeight;
        var r = process.getBoundingClientRect();
        var p = clamp((vh * 0.85 - r.top) / (vh * 0.55));
        process.style.setProperty("--p", p.toFixed(3));
        var last = steps.length - 1;
        steps.forEach(function (li, i) {
          li.classList.toggle("is-lit", p >= (last > 0 ? i / last : 0) - 0.001);
        });
      });
    }

    // Cards in the hero move at slightly different speeds (wide screens only)
    var floating = document.querySelectorAll("[data-parallax]");
    if (floating.length) {
      var wide = window.matchMedia("(min-width: 921px)");
      var hero = floating[0].closest("section") || document.body;
      onScreen(hero, function () {
        var y = window.scrollY || window.pageYOffset || 0;
        floating.forEach(function (el) {
          var speed = wide.matches ? parseFloat(el.getAttribute("data-parallax")) || 0 : 0;
          el.style.transform = speed ? "translate3d(0," + (y * speed).toFixed(1) + "px,0)" : "";
        });
      });
    }
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
