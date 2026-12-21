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
      success: "Bedankt, je bericht is verstuurd! Je hoort binnen een dag van me.",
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
      success: "Thank you, your message has been sent! You'll hear from me within a day.",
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

  // Footer title from footer-config.js. *Stars* around words give them the accent colour.
  function setSplitText(el, text) {
    if (!el) return;
    el.textContent = "";
    text.split(/(\*[^*]+\*)/).forEach(function (part) {
      if (!part) return;
      if (part.charAt(0) === "*" && part.slice(-1) === "*" && part.length > 2) {
        var span = document.createElement("span");
        span.className = "accent";
        span.textContent = part.slice(1, -1);
        el.appendChild(span);
      } else {
        el.appendChild(document.createTextNode(part));
      }
    });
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
    var wide = window.matchMedia("(min-width: 901px)");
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
      }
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

    // Coming from a language card on the home page, e.g. contact.html?taal=ku
    var wantedLang = params.get("taal") || params.get("language");
    var langSelect = form.querySelector("[name=language]");
    if (wantedLang && langSelect) {
      var langOption = langSelect.querySelector('option[data-code="' + wantedLang.replace(/[^a-z]/g, "") + '"]');
      if (langOption) langSelect.value = langOption.value;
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

  /* ---------- Menu previews (computers with a mouse only) ----------
     Hovering a menu item opens a panel under the bar with a preview of that page.
     Moving to another item slides the new preview in from the side you moved to. */
  var previewBox = document.querySelector("[data-nav-preview]");
  var previewMq = window.matchMedia ? window.matchMedia("(hover: hover) and (pointer: fine) and (min-width: 1000px)") : null;
  if (previewBox && previewMq) {
    var headerEl = document.querySelector("[data-header]");
    var triggers = Array.prototype.slice.call(document.querySelectorAll("[data-preview]"));
    var order = triggers.map(function (a) {
      return a.getAttribute("data-preview");
    });
    var panes = {};
    previewBox.querySelectorAll("[data-pane]").forEach(function (pane) {
      panes[pane.getAttribute("data-pane")] = pane;
    });
    var currentKey = null;
    var openTimer = null;
    var closeTimer = null;

    var showPane = function (key) {
      var pane = panes[key];
      if (!pane || key === currentKey) return;
      var from = currentKey === null ? 0 : order.indexOf(key) > order.indexOf(currentKey) ? 1 : -1;
      Object.keys(panes).forEach(function (k) {
        var p = panes[k];
        p.style.setProperty("--from", from);
        p.classList.toggle("is-leaving", k === currentKey);
        p.classList.toggle("is-active", k === key);
      });
      currentKey = key;
      previewBox.style.setProperty("--pv-h", pane.offsetHeight + "px");
      previewBox.classList.add("is-open");
    };

    var closePreview = function () {
      clearTimeout(openTimer);
      previewBox.classList.remove("is-open");
      currentKey = null;
      Object.keys(panes).forEach(function (k) {
        panes[k].classList.remove("is-active", "is-leaving");
      });
    };

    triggers.forEach(function (a) {
      a.addEventListener("pointerenter", function (e) {
        if (e.pointerType !== "mouse" || !previewMq.matches) return;
        clearTimeout(closeTimer);
        clearTimeout(openTimer);
        var key = a.getAttribute("data-preview");
        // A short pause before opening, so passing over the bar doesn't flash it open.
        if (currentKey === null) openTimer = setTimeout(function () { showPane(key); }, 120);
        else showPane(key);
      });
    });
    // Leaving the bar and the panel closes it; moving between them keeps it open.
    var area = headerEl || previewBox;
    area.addEventListener("pointerleave", function () {
      clearTimeout(openTimer);
      closeTimer = setTimeout(closePreview, 180);
    });
    area.addEventListener("pointerenter", function () {
      clearTimeout(closeTimer);
    });
    // Hovering the brand or language link (no preview) closes it as well.
    document.querySelectorAll(".brand, .nav-lang a").forEach(function (el) {
      el.addEventListener("pointerenter", function () {
        clearTimeout(openTimer);
        closeTimer = setTimeout(closePreview, 120);
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closePreview();
    });
    window.addEventListener("scroll", function () {
      if (currentKey !== null && window.scrollY > 400) closePreview();
    }, { passive: true });
  }

  /* ---------- Services on the home page: numbered list with one open panel ----------
     Without JavaScript the list is a table of contents and every panel shows. */
  document.querySelectorAll("[data-tabs]").forEach(function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll("[data-tab]"));
    var panels = tabs.map(function (tab) {
      return document.getElementById(tab.getAttribute("href").slice(1));
    });
    if (!tabs.length || panels.indexOf(null) !== -1) return;
    var list = box.querySelector(".svc-list");
    var marker = document.createElement("span");
    marker.className = "svc-marker";
    marker.setAttribute("aria-hidden", "true");
    box.appendChild(marker);

    list.setAttribute("role", "tablist");
    list.setAttribute("aria-orientation", "vertical");
    tabs.forEach(function (tab, i) {
      tab.parentNode.setAttribute("role", "presentation");
      tab.setAttribute("role", "tab");
      tab.id = "tab-" + panels[i].id;
      tab.setAttribute("aria-controls", panels[i].id);
      panels[i].setAttribute("role", "tabpanel");
      panels[i].setAttribute("aria-labelledby", tab.id);
      panels[i].setAttribute("tabindex", "-1");
    });

    var moveMarker = function (tab) {
      var boxRect = box.getBoundingClientRect();
      var r = tab.getBoundingClientRect();
      marker.style.setProperty("--my", r.top - boxRect.top + "px");
      marker.style.setProperty("--mh", r.height + "px");
    };

    var select = function (index, focusTab) {
      tabs.forEach(function (tab, i) {
        var on = i === index;
        tab.setAttribute("aria-selected", String(on));
        tab.setAttribute("tabindex", on ? "0" : "-1");
        panels[i].hidden = !on;
      });
      moveMarker(tabs[index]);
      if (focusTab) tabs[index].focus();
      // On phones the list scrolls sideways: bring the chosen one into view.
      if (list.scrollWidth > list.clientWidth) {
        var t = tabs[index].parentNode;
        var pad = parseFloat(window.getComputedStyle(list).paddingLeft) || 0;
        list.scrollTo({ left: t.offsetLeft - list.offsetLeft - pad, behavior: "smooth" });
      }
    };

    tabs.forEach(function (tab, i) {
      tab.addEventListener("click", function (e) {
        e.preventDefault();
        select(i, false);
      });
      tab.addEventListener("keydown", function (e) {
        var next = null;
        if (e.key === "ArrowDown" || e.key === "ArrowRight") next = (i + 1) % tabs.length;
        else if (e.key === "ArrowUp" || e.key === "ArrowLeft") next = (i - 1 + tabs.length) % tabs.length;
        else if (e.key === "Home") next = 0;
        else if (e.key === "End") next = tabs.length - 1;
        if (next !== null) {
          e.preventDefault();
          select(next, true);
        }
      });
    });

    box.classList.add("is-tabs");
    // Arriving with a link to one service (#svc-...) opens that one.
    var start = Math.max(0, panels.map(function (p) { return "#" + p.id; }).indexOf(window.location.hash));
    select(start, false);
    window.addEventListener("hashchange", function () {
      var i = panels.map(function (p) { return "#" + p.id; }).indexOf(window.location.hash);
      if (i !== -1) select(i, false);
    });
    window.addEventListener("resize", function () {
      var on = box.querySelector('[aria-selected="true"]');
      if (on) moveMarker(on);
    });
    // Fonts change the size of the list once they load.
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(function () {
        var on = box.querySelector('[aria-selected="true"]');
        if (on) moveMarker(on);
      });
    }
  });

  /* ---------- Steps: "Zo werken we samen" ----------
     Click (or hover with a mouse) a step to see where it sits on the line.
     On phones the line also follows you as you scroll past the steps. */
  document.querySelectorAll("[data-stepper]").forEach(function (stepper) {
    var steps = Array.prototype.slice.call(stepper.querySelectorAll("[data-step]"));
    if (!steps.length) return;
    var active = -1;

    var setActive = function (index) {
      if (index === active) return;
      var forward = index > active;
      steps.forEach(function (step, i) {
        // Pieces of line fill one after another, in the direction you moved.
        var order = forward ? i - Math.max(active, 0) : active - 1 - i;
        step.style.setProperty("--delay", Math.max(order, 0) * 0.12 + "s");
        step.classList.toggle("is-done", i < index);
        step.classList.toggle("is-current", i === index);
        if (i === index) step.setAttribute("aria-current", "step");
        else step.removeAttribute("aria-current");
      });
      active = index;
    };

    steps.forEach(function (step, i) {
      var head = step.querySelector(".step-head");
      if (!head) return;
      var button = document.createElement("button");
      button.type = "button";
      button.className = "step-btn";
      while (head.firstChild) button.appendChild(head.firstChild);
      head.appendChild(button);
      button.addEventListener("click", function () {
        setActive(i);
      });
      button.addEventListener("pointerenter", function (e) {
        if (e.pointerType === "mouse") setActive(i);
      });
    });
    stepper.classList.add("is-interactive");
    setActive(0);

    // Phones: the step in the middle of the screen becomes the current one.
    if ("IntersectionObserver" in window && window.matchMedia) {
      var narrow = window.matchMedia("(max-width: 900px)");
      var io = new IntersectionObserver(
        function (entries) {
          if (!narrow.matches) return;
          entries.forEach(function (entry) {
            if (entry.isIntersecting) setActive(steps.indexOf(entry.target));
          });
        },
        { rootMargin: "-45% 0px -45% 0px" }
      );
      steps.forEach(function (step) {
        io.observe(step);
      });
    }
  });

  /* ---------- Name card: tilts a little towards the mouse ---------- */
  var tilt = document.querySelector("[data-tilt]");
  if (
    tilt &&
    window.matchMedia &&
    window.matchMedia("(hover: hover) and (pointer: fine)").matches &&
    !window.matchMedia("(prefers-reduced-motion: reduce)").matches
  ) {
    var hero = tilt.closest("section") || tilt;
    var frame = null;
    hero.addEventListener("pointermove", function (e) {
      if (frame) return;
      frame = requestAnimationFrame(function () {
        frame = null;
        var r = tilt.getBoundingClientRect();
        var x = (e.clientX - (r.left + r.width / 2)) / window.innerWidth;
        var y = (e.clientY - (r.top + r.height / 2)) / window.innerHeight;
        tilt.style.setProperty("--ry", (x * 10).toFixed(2) + "deg");
        tilt.style.setProperty("--rx", (y * -8).toFixed(2) + "deg");
      });
    });
    hero.addEventListener("pointerleave", function () {
      tilt.style.setProperty("--ry", "0deg");
      tilt.style.setProperty("--rx", "0deg");
    });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
