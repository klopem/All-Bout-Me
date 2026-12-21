/* ==========================================================================
   Klopem — site behaviour
   --------------------------------------------------------------------------
   You normally don't need to edit this file.
     - Availability numbers:  assets/js/availability.js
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
    var submitText = submitBtn ? submitBtn.textContent : "";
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
      submitBtn.textContent = T.sending;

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
          submitBtn.textContent = submitText;
        });
    });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
