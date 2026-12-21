#!/usr/bin/env python3
"""Generates the 12 HTML pages of the Klopem site (Dutch and English).

Edit the texts and settings in this file, then run from the repository folder:

    python3 tools/build.py

The pages are written next to this "tools" folder, together with 404.html.
See README.md, section "Editing with the page generator".
"""
import base64, hashlib, os, sys, textwrap

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAME = "Mohamad Nour Hammadeh"
BRAND = "Klopem"
INITIALS = "MNH"
EMAIL = "klopemserok@gmail.com"
ACCESS_KEY = "b423a85b-623c-4a39-9a06-d2d735d18dd2"
GITHUB = "https://github.com/klopem"
SITE_URL = "https://klopem.github.io/All-Bout-Me/"
# The one small script inside each page's <head>. It marks that JavaScript works ("js")
# and switches the animations on early ("motion"), so text doesn't flash before it animates.
# If main.js never loads, it switches them off again after 3 seconds so nothing stays hidden.
# The security policy allows exactly this script by its fingerprint (JS_HASH), worked out here.
INLINE_JS = ('(function(d){d.classList.add("js");'
             'if(window.matchMedia&&!matchMedia("(prefers-reduced-motion: reduce)").matches&&"IntersectionObserver"in window){'
             'd.classList.add("motion");setTimeout(function(){if(!window.KLOPEM_MOTION)d.classList.remove("motion")},3000)}'
             '})(document.documentElement);')
JS_HASH = base64.b64encode(hashlib.sha256(INLINE_JS.encode()).digest()).decode()
CSP = ("default-src 'self'; script-src 'self' 'sha256-" + JS_HASH + "'; style-src 'self'; img-src 'self'; "
       "font-src 'self'; connect-src 'self' https://api.web3forms.com; "
       "form-action 'self' https://api.web3forms.com https://web3forms.com; "
       "base-uri 'self'; object-src 'none'; frame-src 'none'; upgrade-insecure-requests")
UPDATED_NL = "20 december 2026"
UPDATED_EN = "20 December 2026"

PAGES = {
    "home": {"nl": "index.html", "en": "en/index.html"},
    "services": {"nl": "diensten.html", "en": "en/services.html"},
    "work": {"nl": "werk.html", "en": "en/work.html"},
    "about": {"nl": "over-mij.html", "en": "en/about.html"},
    "contact": {"nl": "contact.html", "en": "en/contact.html"},
    "privacy": {"nl": "privacy.html", "en": "en/privacy.html"},
}

NAV = {
    "nl": [("home", "Home"), ("services", "Diensten"), ("work", "Werk"), ("about", "Over mij")],
    "en": [("home", "Home"), ("services", "Services"), ("work", "Work"), ("about", "About")],
}

UI = {
    "nl": {
        "skip": "Naar de inhoud",
        "nav_label": "Hoofdmenu",
        "home_label": f"{BRAND}, naar de homepage",
        "lang_link": "English",
        "lang_code": "en",
        "lang_label": "Switch to English",
        "contact": "Contact",
        "footer_blurb": "Veilige, betaalbare websites en zorgvuldig projectmanagement voor ondernemers in Eindhoven en Noord-Brabant.",
        "footer_pages": "Pagina's",
        "footer_contact": "Contact",
        "region": "Noord-Brabant, Nederland",
        "privacy": "Privacyverklaring",
        "locale": "nl_NL",
        "og_alt": "projectmanager in Noord-Brabant",
    },
    "en": {
        "skip": "Skip to content",
        "nav_label": "Main menu",
        "home_label": f"{BRAND}, go to the home page",
        "lang_link": "Nederlands",
        "lang_code": "nl",
        "lang_label": "Naar de Nederlandse versie",
        "contact": "Contact",
        "footer_blurb": "Secure, affordable websites and careful project management for businesses in Eindhoven and North Brabant.",
        "footer_pages": "Pages",
        "footer_contact": "Contact",
        "region": "North Brabant, the Netherlands",
        "privacy": "Privacy notice",
        "locale": "en_GB",
        "og_alt": "project manager in North Brabant",
    },
}


def href(from_lang, page, to_lang=None, frag=""):
    """Relative link from a page in `from_lang` to `page` in `to_lang`."""
    to_lang = to_lang or from_lang
    target = PAGES[page][to_lang]
    if from_lang == "en":
        target = target[3:] if target.startswith("en/") else "../" + target
    return target + frag


def asset(lang, path):
    return ("../" if lang == "en" else "") + "assets/" + path


# ---------------------------------------------------------------- small building blocks

ARROW = ('<svg class="icon-arrow" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false">'
         '<path d="M3 8h9.5M8.75 4.25 12.5 8l-3.75 3.75" fill="none" stroke="currentColor" '
         'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# Simple line icons (48x48), drawn with the text colour.
ICONS = {
    "website": '<rect x="5" y="9" width="38" height="30" rx="5"/><path d="M5 17h38"/><path d="M10 13h.01M14 13h.01M18 13h.01"/><path d="M12 25h14M12 31h22"/>',
    "software": '<path d="M17 15 8 24l9 9M31 15l9 9-9 9M27 11l-6 26"/>',
    "project-management": '<rect x="6" y="8" width="10" height="32" rx="3"/><rect x="19" y="8" width="10" height="21" rx="3"/><rect x="32" y="8" width="10" height="26" rx="3"/>',
    "research": '<path d="M27 6H13a3 3 0 0 0-3 3v30a3 3 0 0 0 3 3h10"/><path d="M27 6l9 9v7"/><path d="M27 6v9h9"/><path d="M16 18h7M16 24h11"/><circle cx="32" cy="33" r="6"/><path d="m36.5 37.5 5 5"/>',
    "print-design": '<rect x="10" y="5" width="28" height="38" rx="3"/><circle cx="19" cy="15.5" r="3.5"/><path d="m10 34 9-9 7 7 4-4 8 8"/>',
    "maintenance": '<path d="M24 5 9 11v11c0 9.5 6.3 17.3 15 20 8.7-2.7 15-10.5 15-20V11L24 5Z"/><path d="m17.5 24 4.5 4.5 8.5-9"/>',
    "other": '<path d="M9 10h30a4 4 0 0 1 4 4v16a4 4 0 0 1-4 4H22l-8 7v-7H9a4 4 0 0 1-4-4V14a4 4 0 0 1 4-4Z"/><path d="M20 19a4 4 0 1 1 5.5 3.7c-1 .4-1.5 1.2-1.5 2.3M24 29h.01"/>',
    "lock": '<rect x="10" y="21" width="28" height="21" rx="4"/><path d="M16 21v-6a8 8 0 0 1 16 0v6"/><path d="M24 29v5"/>',
    "talk": '<path d="M8 9h24a4 4 0 0 1 4 4v12a4 4 0 0 1-4 4H19l-7 6v-6H8a4 4 0 0 1-4-4V13a4 4 0 0 1 4-4Z"/><path d="M12 17h16M12 22h10"/><path d="M40 17h0a4 4 0 0 1 4 4v11a4 4 0 0 1-4 4h-2v5l-6-5h-6"/>',
    "seats": '<circle cx="17" cy="16" r="5"/><circle cx="33" cy="16" r="5"/><path d="M7 38c0-6 4.5-10 10-10s10 4 10 10"/><path d="M27.5 29.5A10 10 0 0 1 33 28c5.5 0 9 4 9 10"/>',
    "check": '<circle cx="24" cy="24" r="18"/><path d="m16 24.5 5.5 5.5L32 19"/>',
}


def icon(name, cls="icon", size=48):
    return (f'<svg class="{cls}" viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true" focusable="false" '
            f'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


def btn(label, url, kind="primary", label_attr=""):
    """A rounded button. Primary (red) buttons get the white circle with an arrow."""
    if kind == "primary":
        return (f'<a class="btn btn-primary" href="{url}"><span{label_attr}>{label}</span>'
                f'<span class="btn-icon" aria-hidden="true">{ARROW}</span></a>')
    return f'<a class="btn btn-{kind}" href="{url}">{label}</a>'


def more(label, url):
    """A red text link with an arrow, like "More information ->"."""
    return f'<a class="link-arrow" href="{url}">{label}{ARROW}</a>'


def split(text):
    """Heading text that slides up word by word. Put *stars* around words to make them red.
    Screen readers read the plain sentence; the animated copy is hidden from them."""
    plain = text.replace("*", "")
    out, accent = [], False
    for w in text.split(" "):
        if w.startswith("*"):
            accent, w = True, w[1:]
        end = w.endswith("*")
        if end:
            w = w[:-1]
        out.append(f'<span class="w{" accent" if accent else ""}"><span>{w}</span></span>')
        if end:
            accent = False
    return f'<span class="visually-hidden">{plain}</span><span class="split" aria-hidden="true">{" ".join(out)}</span>'


def art_lines(uid, cls="art-lines"):
    """Decorative thin lines that bulge in and out (drawn, not a photo)."""
    import math
    n = 44
    rings = []
    for i in range(n):
        t = i / (n - 1)
        env = abs(math.sin(math.pi * t * 2.6)) ** 0.85
        x = 10 + t * 380
        rings.append(f'<ellipse cx="{x:.1f}" cy="120" rx="{4 + 20 * env:.1f}" ry="{5 + 105 * env:.1f}"/>')
    return (f'<svg class="{cls}" viewBox="0 0 400 240" width="400" height="240" aria-hidden="true" focusable="false">'
            f'<defs><linearGradient id="{uid}" x1="0" y1="0" x2="1" y2="0">'
            '<stop offset="0" stop-color="#f5f5f7" stop-opacity="0.35"/>'
            '<stop offset="0.5" stop-color="#c8102e"/>'
            '<stop offset="1" stop-color="#ff5a6e"/></linearGradient></defs>'
            f'<g fill="none" stroke="url(#{uid})" stroke-width="1">{"".join(rings)}</g></svg>')


def page_head(h1, lead):
    return f"""<section class="page-head" aria-labelledby="page-title">
  <div class="container">
    <h1 id="page-title" data-split>{split(h1)}</h1>
    <p class="lead" data-reveal>{lead}</p>
  </div>
</section>"""


def header(lang, current):
    u = UI[lang]
    items = []
    for key, label in NAV[lang]:
        cur = ' aria-current="page"' if key == current else ""
        items.append(f'            <li><a href="{href(lang, key)}"{cur}>{label}</a></li>')
    other = "en" if lang == "nl" else "nl"
    items.append(
        f'            <li class="nav-lang"><a href="{href(lang, current, other)}" hreflang="{u["lang_code"]}" lang="{u["lang_code"]}" title="{u["lang_label"]}">{u["lang_link"]}</a></li>'
    )
    cur = ' aria-current="page"' if current == "contact" else ""
    items.append(f'            <li class="nav-cta"><a href="{href(lang, "contact")}"{cur}><span>{u["contact"]}</span><span class="btn-icon" aria-hidden="true">{ARROW}</span></a></li>')
    nav_items = "\n".join(items)
    return f"""  <a class="skip-link" href="#main">{u["skip"]}</a>

  <header class="site-header">
    <div class="container">
      <div class="header-bar">
        <a class="brand" href="{href(lang, "home")}" aria-label="{u["home_label"]}">
          <span class="brand-mark" aria-hidden="true">{INITIALS}</span>
          <span>{BRAND}</span>
        </a>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
          <span class="nav-toggle-icon" aria-hidden="true"></span>
          <span>Menu</span>
        </button>
        <nav class="site-nav" id="site-nav" aria-label="{u["nav_label"]}">
          <ul class="nav-list">
{nav_items}
          </ul>
        </nav>
      </div>
    </div>
  </header>
"""


FOOTER_TEXT = {
    "nl": dict(title="Laten we *samenwerken.*",
               text="Vertel kort wat je zoekt. Je krijgt binnen een dag antwoord, in het Nederlands, Engels, Koerdisch, Turks of Arabisch.",
               button="Vraag een offerte aan", email_btn="Stuur een e-mail",
               av_h="Beschikbaarheid", av_label="Beschikbaar", unit="klanten", of="van",
               av_status="Er is plek voor je project. Nieuwe opdrachten kunnen direct starten.",
               pages="Pagina's", contact="Contact", lang_h="Taal", kvk="KvK"),
    "en": dict(title="Let's work *together.*",
               text="Tell me briefly what you're looking for. You'll hear back within a day, in Dutch, English, Kurdish, Turkish or Arabic.",
               button="Request a quote", email_btn="Send an email",
               av_h="Availability", av_label="Available", unit="clients", of="of",
               av_status="There's room for your project. New work can start right away.",
               pages="Pages", contact="Contact", lang_h="Language", kvk="KvK"),
}


def footer(lang, current):
    """The footer. Which parts show is set in assets/js/footer-config.js;
    this HTML holds the standard version (also shown without JavaScript)."""
    u = UI[lang]
    f = FOOTER_TEXT[lang]
    links = "\n".join(
        f'              <li><a href="{href(lang, k)}">{label}</a></li>' for k, label in NAV[lang]
    )
    links += f'\n              <li><a href="{href(lang, "contact")}">{u["contact"]}</a></li>'
    other = "en" if lang == "nl" else "nl"
    slots = "\n".join('            <li class="slot"></li>' for _ in range(10))
    # The contact page already shows the contact details and the client counter.
    top_hidden = " hidden" if current == "contact" else ""
    kvk_comment = (
        "<!-- KvK-nummer en dit onderste regeltje zet je aan in assets/js/footer-config.js -->"
        if lang == "nl"
        else "<!-- Turn on your KvK number and this bottom line in assets/js/footer-config.js -->"
    )
    return f"""  <footer class="site-footer" data-footer data-layout="wide">
    <!-- What the footer shows is set in assets/js/footer-config.js -->
    <div class="container">
      <div class="footer-top" data-footer-top{top_hidden}>
        <div class="footer-cta" data-footer-part="contact"{top_hidden}>
          <h2 class="footer-title" data-split data-footer-title>{split(f["title"])}</h2>
          <p class="footer-text" data-footer-text>{f["text"]}</p>
          <a class="footer-email" href="mailto:{EMAIL}">{EMAIL}</a>
          <div class="btn-row">
            {btn(f["button"], href(lang, "contact"), label_attr=" data-footer-button")}
            <a class="btn btn-secondary" href="mailto:{EMAIL}">{f["email_btn"]}</a>
          </div>
        </div>
        <div class="footer-av" data-footer-part="availability" data-availability data-state="open"{top_hidden}>
          <div class="board-head">
            <h2>{f["av_h"]}</h2>
            <span class="status-pill"><span class="status-dot" aria-hidden="true"></span><span data-av-label>{f["av_label"]}</span></span>
          </div>
          <p class="board-count">
            <span class="board-number"><span data-av-active>0</span><span class="of" aria-hidden="true">/</span><span class="visually-hidden"> {f["of"]} </span><span class="of" data-av-max>10</span></span>
            <span class="board-unit">{f["unit"]}</span>
          </p>
          <ol class="slots" data-av-slots aria-hidden="true">
{slots}
          </ol>
          <p data-av-status>{f["av_status"]}</p>
        </div>
      </div>

      <div class="footer-links" data-footer-part="links">
        <div class="footer-brand">
          <a class="brand" href="{href(lang, "home")}" aria-label="{u["home_label"]}">
            <span class="brand-mark" aria-hidden="true">{INITIALS}</span>
            <span>{BRAND}</span>
          </a>
          <p>{u["footer_blurb"]}</p>
        </div>
        <nav aria-label="{f["pages"]}">
          <h2>{f["pages"]}</h2>
          <ul>
{links}
          </ul>
        </nav>
        <div>
          <h2>{f["contact"]}</h2>
          <ul data-footer-extra>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="{GITHUB}" rel="me">GitHub</a></li>
            <li>{u["region"]}</li>
          </ul>
        </div>
        <div>
          <h2>{f["lang_h"]}</h2>
          <ul>
            <li><a href="{href(lang, current, other)}" hreflang="{u["lang_code"]}" lang="{u["lang_code"]}">{u["lang_link"]}</a></li>
          </ul>
        </div>
      </div>

      {kvk_comment}
      <div class="footer-legal" data-footer-part="legal" hidden>
        <p>&copy; <span data-year>2026</span> {BRAND}, {NAME}<span data-footer-kvk hidden> &middot; {f["kvk"]} <span data-footer-kvk-number></span></span></p>
        <p><a href="{href(lang, "privacy")}">{u["privacy"]}</a></p>
      </div>
    </div>
  </footer>
"""


def page(lang, key, title, description, body):
    u = UI[lang]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <!-- Security policy: only lets this page load files from this site and send the form to Web3Forms.
       Adding an outside service later (e.g. visitor statistics)? Add its address here on every page. See README.md. -->
  <meta http-equiv="Content-Security-Policy" content="{CSP}">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="author" content="{NAME}">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0b0b0c">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{BRAND}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:locale" content="{u["locale"]}">
  <meta property="og:image" content="{SITE_URL}assets/img/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{BRAND}: {NAME}, {u["og_alt"]}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{asset(lang, "img/favicon.svg")}" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{asset(lang, "img/apple-touch-icon.png")}">
  <link rel="stylesheet" href="{asset(lang, "css/style.css")}">
  <script>{INLINE_JS}</script>
  <script src="{asset(lang, "js/availability.js")}" defer></script>
  <script src="{asset(lang, "js/footer-config.js")}" defer></script>
  <script src="{asset(lang, "js/main.js")}" defer></script>
</head>
<body data-page="{key}">
{header(lang, key)}
  <main id="main">
{body.rstrip()}
  </main>

{footer(lang, key)}</body>
</html>
"""


def indent(html, n=4):
    return textwrap.indent(textwrap.dedent(html).strip("\n"), " " * n) + "\n"


# ---------------------------------------------------------------- shared pieces

def board(lang, compact=False, title_id="availability-title", meta=True):
    if lang == "nl":
        t = dict(title="Beschikbaarheid", label="Beschikbaar", unit="klanten op dit moment", of="van",
                 status="Er is plek voor je project. Nieuwe opdrachten kunnen direct starten.",
                 free="Vrije plekken", next="Verwacht vrij", reply="Reactietijd", reply_v="Binnen een dag",
                 updated="Bijgewerkt", updated_v=UPDATED_NL)
    else:
        t = dict(title="Availability", label="Available", unit="clients right now", of="of",
                 status="There's room for your project. New work can start right away.",
                 free="Free spots", next="Expected opening", reply="Reply time", reply_v="Within a day",
                 updated="Last updated", updated_v=UPDATED_EN)
    slots = "\n".join('    <li class="slot"></li>' for _ in range(10))
    cls = "board board-compact" if compact else "board"
    meta_html = f"""
  <dl class="board-meta">
    <div><dt>{t["free"]}</dt><dd data-av-free>10</dd></div>
    <div data-av-next-wrap hidden><dt>{t["next"]}</dt><dd data-av-next></dd></div>
    <div><dt>{t["reply"]}</dt><dd>{t["reply_v"]}</dd></div>
    <div data-av-updated-wrap><dt>{t["updated"]}</dt><dd data-av-updated>{t["updated_v"]}</dd></div>
  </dl>""" if meta else ""
    return f"""<section class="{cls}" data-availability data-state="open" aria-labelledby="{title_id}">
  <!-- The numbers here are filled in from assets/js/availability.js -->
  <div class="board-head">
    <h2 class="board-title" id="{title_id}">{t["title"]}</h2>
    <span class="status-pill"><span class="status-dot" aria-hidden="true"></span><span data-av-label>{t["label"]}</span></span>
  </div>
  <p class="board-count">
    <span class="board-number"><span data-av-active>0</span><span class="of" aria-hidden="true">/</span><span class="visually-hidden"> {t["of"]} </span><span class="of" data-av-max>10</span></span>
    <span class="board-unit">{t["unit"]}</span>
  </p>
  <ol class="slots" data-av-slots aria-hidden="true">
{slots}
  </ol>
  <p class="board-status" data-av-status>{t["status"]}</p>{meta_html}
</section>"""


# ---------------------------------------------------------------- content

SERVICES = {
    "nl": [
        dict(id="websites", value="website", title="Websites",
             short="Overzichtelijke, veilige websites die goed werken op telefoon en computer.",
             desc="Een website die er verzorgd uitziet, snel laadt en goed werkt op elke telefoon, tablet en computer. Met aandacht voor veiligheid en onderhoud, zodat je er lang plezier van hebt.",
             items=["Landingspagina's voor een product, dienst of actie", "Websites voor kleine bedrijven en starters",
                    "Kleine webwinkels", "Een bestaande website vernieuwen",
                    "Beveiliging en onderhoud: HTTPS, updates en back-ups"],
             cta="Offerte voor een website"),
        dict(id="software", value="software", title="Code en software",
             short="Scripts, kleine apps en automatisering die je tijd besparen.",
             desc="Doe je elke week dezelfde handelingen op de computer? Of zoek je een klein programma dat precies doet wat jij nodig hebt? Dan schrijf ik het voor je.",
             items=["Scripts die herhalend werk overnemen, bijvoorbeeld in Python", "Koppelingen tussen systemen (API's)",
                    "Kleine web-apps en hulpmiddelen", "Automatisering van terugkerende taken"],
             cta="Offerte voor software"),
        dict(id="projectmanagement", value="project-management", title="Projectmanagement",
             short="Planning, taken en deadlines op een rij, zodat iedereen weet wat er moet gebeuren.",
             desc="Een project met veel losse eindjes? Ik zet alles op een rij: wat er moet gebeuren, door wie en wanneer. Zo houd jij overzicht en blijft het project op koers.",
             items=["Planning en roadmaps", "Werken volgens Agile en Scrum", "Taken verdelen en deadlines bewaken",
                    "Afstemming tussen alle betrokkenen"],
             cta="Offerte voor projectmanagement"),
        dict(id="onderzoek", value="research", title="Onderzoek en documenten",
             short="Grondig uitgezocht en helder opgeschreven: rapporten, samenvattingen en handleidingen.",
             desc="Ik zoek dingen graag tot op de bodem uit. Je krijgt een goed onderbouwd document dat helder geschreven is en prettig leest.",
             items=["Onderzoeksrapporten over een markt, onderwerp of idee", "Samenvattingen en adviesdocumenten",
                    "Handleidingen en uitleg in gewone taal"],
             cta="Offerte voor onderzoek"),
        dict(id="drukwerk", value="print-design", title="Posters en flyers",
             short="Nuchter, betaalbaar drukwerk dat doet wat het moet doen.",
             desc="Geen dure bureauprijzen, wel een ontwerp dat zijn werk doet: duidelijk, verzorgd en goed leesbaar. Klaar om te printen of online te delen.",
             items=["Posters", "Flyers", "Ander klein drukwerk, zoals folders en kaarten"],
             cta="Offerte voor drukwerk"),
        dict(id="anders", value="other", title="Iets anders?",
             short="Vraag het gewoon. Als ik het niet goed kan, zeg ik dat eerlijk.",
             desc="Staat jouw klus er niet tussen? Vraag het gewoon. Als ik het goed kan, help ik je graag. Kan ik het niet, dan zeg ik dat eerlijk.",
             items=[], cta="Stel je vraag"),
    ],
    "en": [
        dict(id="websites", value="website", title="Websites",
             short="Clear, secure websites that work well on phones and computers.",
             desc="A website that looks polished, loads fast and works well on every phone, tablet and computer. Built with security and maintenance in mind, so it keeps serving you for years.",
             items=["Landing pages for a product, service or campaign", "Websites for small businesses and start-ups",
                    "Small online shops", "Redesigning an existing website",
                    "Security and maintenance: HTTPS, updates and backups"],
             cta="Get a quote for a website"),
        dict(id="software", value="software", title="Code and software",
             short="Scripts, small apps and automation that save you time.",
             desc="Do you repeat the same steps on your computer every week? Or need a small program that does exactly what you need? I'll write it for you.",
             items=["Scripts that take over repetitive work, for example in Python", "Connections between systems (APIs)",
                    "Small web apps and tools", "Automating recurring tasks"],
             cta="Get a quote for software"),
        dict(id="project-management", value="project-management", title="Project management",
             short="Planning, tasks and deadlines in one place, so everyone knows what needs to happen.",
             desc="A project with lots of loose ends? I'll put everything in order: what needs to happen, who does it and when. You keep the overview and the project stays on track.",
             items=["Planning and roadmaps", "Working with Agile and Scrum", "Dividing tasks and keeping an eye on deadlines",
                    "Keeping everyone involved on the same page"],
             cta="Get a quote for project management"),
        dict(id="research", value="research", title="Research and documents",
             short="Thoroughly researched and clearly written: reports, summaries and guides.",
             desc="I like to get to the bottom of things. You get a well-supported document that's clearly written and easy to read.",
             items=["Research reports on a market, topic or idea", "Summaries and advisory documents",
                    "Guides and explanations in plain language"],
             cta="Get a quote for research"),
        dict(id="print-design", value="print-design", title="Posters and flyers",
             short="Down-to-earth, affordable print design that does its job.",
             desc="No expensive agency prices, just a design that does its job: clear, tidy and easy to read. Ready to print or share online.",
             items=["Posters", "Flyers", "Other small print work, such as leaflets and cards"],
             cta="Get a quote for print design"),
        dict(id="other", value="other", title="Something else?",
             short="Just ask. If it's not something I do well, I'll tell you honestly.",
             desc="Is your job not on the list? Just ask. If I can do it well, I'm happy to help. If I can't, I'll tell you honestly.",
             items=[], cta="Ask your question"),
    ],
}

# Language tiles: (code on the tile, tile style, name, small line under it)
LANG_TILES = {
    "nl": [("NL", "tile-red", "Nederlands", "Taal van deze site"),
           ("EN", "tile-white", "Engels", '<span lang="en">English</span>'),
           ("KU", "tile-black", "Koerdisch", '<span lang="ku">Kurdî (Kurmancî)</span>'),
           ("TR", "tile-red", "Turks", '<span lang="tr">Türkçe</span>'),
           ("AR", "tile-white", "Arabisch", '<span lang="ar" dir="rtl">العربية</span>')],
    "en": [("NL", "tile-red", "Dutch", '<span lang="nl">Nederlands</span>'),
           ("EN", "tile-white", "English", "Language of this site"),
           ("KU", "tile-black", "Kurdish", '<span lang="ku">Kurdî (Kurmancî)</span>'),
           ("TR", "tile-red", "Turkish", '<span lang="tr">Türkçe</span>'),
           ("AR", "tile-white", "Arabic", '<span lang="ar" dir="rtl">العربية</span>')],
}

# ---------------------------------------------------------------- HOME

def home(lang):
    s = SERVICES[lang]
    m = MAINT[lang]
    if lang == "nl":
        t = dict(
            title=f"{BRAND} | {NAME}, projectmanager in Noord-Brabant",
            desc="Veilige, betaalbare websites, code, projectmanagement, onderzoek en drukwerk voor ondernemers in Eindhoven en Noord-Brabant. Vraag vrijblijvend een offerte aan.",
            eyebrow=f"{BRAND} · Eindhoven en Noord-Brabant",
            h1="Niet de snelste. Wel de *zorgvuldigste.*",
            intro=f"Ik ben <strong>{NAME}</strong>, projectmanager uit Noord-Brabant. Onder de naam {BRAND} bouw ik veilige, betaalbare websites en houd ik projecten overzichtelijk, van eerste idee tot lancering.",
            b1="Vraag een offerte aan", b2="Bekijk mijn diensten",
            note="Ik reageer zo snel mogelijk, altijd binnen een dag.",
            art="Zorgvuldig gebouwd<br>in Noord-Brabant",
            price_label="vanaf, voor een website van 1 pagina",
            s_eyebrow="Diensten",
            s_h2="Waar ik je mee help",
            s_lead="Zes soorten klussen, één aanpak: eerlijk, zorgvuldig en zonder vakjargon.",
            s_all="Alle diensten en prijzen",
            s_list="Overzicht van de diensten",
            from_="Vanaf", more="Meer informatie",
            maint_desc="Een website is nooit helemaal af. Ik houd hem veilig, up-to-date en online, met een pakket dat bij jou past.",
            per_month="per maand",
            other=f'Staat jouw klus er niet tussen? <a class="text-link" href="{href(lang, "contact")}">Vraag het gewoon</a>. Als ik het niet goed kan, zeg ik dat eerlijk.',
            stats_h2="Eerlijk in cijfers",
            stats=[("24", "uur", "maximaal, tot je antwoord hebt op je bericht", ""),
                   ("10", "", "klanten tegelijk, zodat iedereen aandacht krijgt", " data-av-max-count"),
                   ("5", "", "talen waarin je met me kunt praten", "")],
            l_h2="In jouw taal",
            l_lead="Uitleg in de taal waarin jij je het prettigst voelt. Zo zijn er geen misverstanden.",
            l_note="Arabisch: spreken en lezen, niet schrijven.",
            why_h2="Waarom Klopem",
            why_lead="Eerlijk, zorgvuldig en zonder vakjargon. Dit krijg je als je met mij werkt.",
            statement="Ik ben net begonnen. Daarom krijgt jouw project al mijn aandacht.",
            statement_sub="Ik ben perfectionistisch. Ik controleer alles twee keer, ook als dat iets meer tijd kost. Jij krijgt een eerlijke prijs en een resultaat dat klopt.",
            cards=[("lock", "Veilig vanaf het begin", "Een beveiligde verbinding (HTTPS), zo min mogelijk persoonsgegevens en bescherming tegen spam. Veiligheid is geen extraatje."),
                   ("talk", "Geen vakjargon", "Je hoeft niets van techniek te weten. Ik leg alles uit in gewone taal en neem de tijd voor je vragen."),
                   ("NUM", "Alles twee keer gecontroleerd", "Elke pagina, elke tekst en elk formulier test ik minstens twee keer voordat het live gaat."),
                   ("seats", "Een beperkt aantal klanten", "Ik ben ook student, dus ik neem maar een beperkt aantal klanten tegelijk aan. Hoeveel plek er nu is, zie je bovenaan deze pagina.")],
            p_h2="Zo werken we samen",
            p_lead="Vijf duidelijke stappen. Je weet altijd waar we staan.",
            steps=[
                ("Kennismaken", "We bespreken wat je nodig hebt, wat je budget is en wanneer het klaar moet zijn."),
                ("Plannen", "Je krijgt een offerte en een realistische planning. Pas als jij akkoord geeft, begin ik."),
                ("Bouwen", "Ik ga aan de slag en laat tussendoor zien hoe het ervoor staat. Jouw feedback neem ik mee."),
                ("Lanceren", "Alles wordt grondig getest voordat het live gaat of naar de drukker gaat."),
                ("Nazorg", "Na de oplevering blijf ik bereikbaar voor vragen, kleine aanpassingen en onderhoud."),
            ],
        )
    else:
        t = dict(
            title=f"{BRAND} | {NAME}, project manager in North Brabant",
            desc="Secure, affordable websites, code, project management, research and print design for businesses in Eindhoven and North Brabant. Request a free, no-obligation quote.",
            eyebrow=f"{BRAND} · Eindhoven and North Brabant",
            h1="Not the fastest. The most *careful.*",
            intro=f"I'm <strong>{NAME}</strong>, a project manager from North Brabant in the Netherlands. Under the name {BRAND}, I build secure, affordable websites and keep projects organised, from first idea to launch.",
            b1="Request a quote", b2="See my services",
            note="I reply as fast as I can, always within a day.",
            art="Carefully built<br>in North Brabant",
            price_label="from, for a one-page website",
            s_eyebrow="Services",
            s_h2="What I can help with",
            s_lead="Six kinds of work, one approach: honest, careful and free of jargon.",
            s_all="All services and prices",
            s_list="Overview of the services",
            from_="From", more="More information",
            maint_desc="A website is never completely finished. I keep it safe, up to date and online, with a plan that suits you.",
            per_month="per month",
            other=f'Is your job not on the list? <a class="text-link" href="{href(lang, "contact")}">Just ask</a>. If it\'s not something I do well, I\'ll tell you honestly.',
            stats_h2="Honest numbers",
            stats=[("24", "hrs", "at most, until you have an answer to your message", ""),
                   ("10", "", "clients at a time, so everyone gets attention", " data-av-max-count"),
                   ("5", "", "languages you can talk to me in", "")],
            l_h2="In your language",
            l_lead="Explanations in the language you're most comfortable with, so nothing gets lost in translation.",
            l_note="Arabic: speaking and reading, not writing.",
            why_h2="Why Klopem",
            why_lead="Honest, careful and free of jargon. Here's what you get when you work with me.",
            statement="I'm just starting out. That's why your project gets my full attention.",
            statement_sub="I'm a perfectionist. I check everything twice, even when that takes a little longer. You get a fair price and a result that's right.",
            cards=[("lock", "Secure from the start", "A secure connection (HTTPS), as little personal data as possible and protection against spam. Security isn't an extra."),
                   ("talk", "No jargon", "You don't need to know anything about technology. I explain everything in plain language and take time for your questions."),
                   ("NUM", "Everything checked twice", "I test every page, every text and every form at least twice before it goes live."),
                   ("seats", "A limited number of clients", "I'm also a student, so I only take on a limited number of clients at a time. You can see how much room there is at the top of this page.")],
            p_h2="How we'll work together",
            p_lead="Five clear steps. You always know where things stand.",
            steps=[
                ("Get acquainted", "We talk about what you need, your budget and when it needs to be ready."),
                ("Plan", "You get a quote and a realistic schedule. I only start once you agree."),
                ("Build", "I get to work and show you progress along the way. Your feedback is taken on board."),
                ("Launch", "Everything is tested thoroughly before it goes live or goes to the printer."),
                ("Aftercare", "After delivery, I stay available for questions, small changes and maintenance."),
            ],
        )

    # --- the six services for the scrolling showcase
    showcase = []
    for x in s[:5]:
        amount, unit, _ = PRICES[lang][x["value"]]
        showcase.append(dict(id=x["id"], key=x["value"], title=x["title"], desc=x["desc"], chips=x["items"][:3],
                             price=f'{t["from_"]} <strong>{amount}</strong> {unit}',
                             url=href(lang, "services", frag="#" + x["id"])))
    showcase.append(dict(id=m["id"], key="maintenance", title=m["h2"], desc=t["maint_desc"],
                         chips=[f'{p["name"]} {p["price"]}' for p in m["plans"]],
                         price=f'{t["from_"]} <strong>{m["plans"][0]["price"]}</strong> {t["per_month"]}',
                         url=href(lang, "services", frag="#" + m["id"])))
    nav_items, cards = [], []
    for i, c in enumerate(showcase, 1):
        num = f"{i:02d}"
        nav_items.append(f'            <li><a href="#svc-{c["id"]}"><span class="num">{num}</span><span>{c["title"]}</span></a></li>')
        chips = "".join(f"<li>{ch}</li>" for ch in c["chips"])
        cards.append(f"""      <li class="showcase-card spot" id="svc-{c["id"]}" data-showcase-card>
        <div class="card-top">
          <span class="card-num">{num}</span>
          {icon(c["key"], "card-icon")}
        </div>
        <h3>{c["title"]}</h3>
        <p>{c["desc"]}</p>
        <ul class="card-chips">{chips}</ul>
        <div class="card-foot">
          <p class="card-price">{c["price"]}</p>
          {more(t["more"], c["url"])}
        </div>
      </li>""")
    nav_items = "\n".join(nav_items)
    cards = "\n".join(cards)

    marquee_items = "".join(f"<li>{c['title']}</li>" for c in showcase)
    stats = "\n".join(
        f"""      <li>
        <p class="stat-num"><span data-count="{n}"{attr}>{n}</span>{(" <small>" + u + "</small>") if u else ""}</p>
        <p class="stat-label">{label}</p>
      </li>""" for n, u, label, attr in t["stats"]
    )
    langs = "\n".join(
        f"""      <li class="tile spot">
        <span class="tile-icon {cls}" aria-hidden="true">{code}</span>
        <span class="tile-name">{name}</span>
        <span class="tile-value">{value}</span>
      </li>""" for code, cls, name, value in LANG_TILES[lang]
    )
    why = []
    for ic, h, p in t["cards"]:
        if ic == "NUM":
            why.append(f"""      <li class="bento-card bento-num spot">
        <p class="stat-num" aria-hidden="true"><span data-count="2">2</span>×</p>
        <h3>{h}</h3>
        <p>{p}</p>
      </li>""")
        else:
            why.append(f"""      <li class="bento-card spot">
        {icon(ic)}
        <h3>{h}</h3>
        <p>{p}</p>
      </li>""")
    why_wide = f"""      <li class="bento-card bento-wide spot">
        {art_lines("art-why")}
        <div>
          <h3>{t["statement"]}</h3>
          <p>{t["statement_sub"]}</p>
        </div>
      </li>"""
    why = "\n".join([why_wide, why[0], why[1], why[2], why[3]])
    steps = "\n".join(
        f"""        <li>
          <h3>{a}</h3>
          <p>{b}</p>
        </li>""" for a, b in t["steps"]
    )
    web_price = PRICES[lang]["website"][0].replace("€", "")

    body = f"""
<section class="hero" aria-labelledby="hero-title">
  <div class="container hero-grid">
    <div>
      <p class="eyebrow" data-reveal><span class="eyebrow-dot" aria-hidden="true"></span>{t["eyebrow"]}</p>
      <h1 class="hero-title" id="hero-title">{split(t["h1"])}</h1>
      <p class="hero-intro" data-reveal>{t["intro"]}</p>
      <div class="btn-row" data-reveal>
        {btn(t["b1"], href(lang, "contact"))}
        {btn(t["b2"], href(lang, "services"), "secondary")}
      </div>
      <p class="hero-note" data-reveal>{icon("check", "icon-arrow", 16)}{t["note"]}</p>
    </div>
    <div class="hero-bento" data-reveal-group>
      <div class="bento-av" data-parallax="-0.035">
{textwrap.indent(board(lang, compact=True, meta=False), "        ")}
      </div>
      <div class="bento-item bento-art spot" data-parallax="0.03">
        {art_lines("art-hero")}
        <p>{t["art"]}</p>
      </div>
      <div class="bento-item bento-stat spot" data-parallax="0.06">
        <p class="stat-num">€<span data-count="{web_price}">{web_price}</span></p>
        <p>{t["price_label"]}</p>
      </div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true">
  <div class="marquee-track">
    <ul>{marquee_items}</ul>
    <ul>{marquee_items}</ul>
  </div>
</div>

<section class="section showcase" aria-labelledby="services-title" data-showcase>
  <div class="container showcase-grid">
    <div class="showcase-sticky">
      <p class="eyebrow" data-reveal><span class="eyebrow-dot" aria-hidden="true"></span>{t["s_eyebrow"]}</p>
      <h2 id="services-title" data-split>{split(t["s_h2"])}</h2>
      <p class="lead" data-reveal>{t["s_lead"]}</p>
      <div class="showcase-index" data-reveal>
        <div class="showcase-progress" aria-hidden="true"><span></span></div>
        <ol class="showcase-nav" aria-label="{t["s_list"]}">
{nav_items}
        </ol>
      </div>
      <p data-reveal>{more(t["s_all"], href(lang, "services"))}</p>
    </div>
    <div>
      <ol class="showcase-cards">
{cards}
      </ol>
      <p class="showcase-other" data-reveal>{t["other"]}</p>
    </div>
  </div>
</section>

<section class="section flush-top" aria-labelledby="stats-title">
  <div class="container">
    <div class="stats">
      <h2 id="stats-title" data-split>{split(t["stats_h2"])}</h2>
      <ul class="stats-list" data-reveal-group>
{stats}
      </ul>
    </div>
  </div>
</section>

<section class="section flush-top" aria-labelledby="langs-title">
  <div class="container">
    <div class="split-head">
      <h2 id="langs-title" data-split>{split(t["l_h2"])}</h2>
      <p class="lead" data-reveal>{t["l_lead"]}</p>
    </div>
    <ul class="tiles" data-reveal-group>
{langs}
    </ul>
    <p class="tiles-note" data-reveal>{t["l_note"]}</p>
  </div>
</section>

<section class="section flush-top" aria-labelledby="why-title">
  <div class="container">
    <div class="split-head">
      <h2 id="why-title" data-split>{split(t["why_h2"])}</h2>
      <p class="lead" data-reveal>{t["why_lead"]}</p>
    </div>
    <ul class="bento" data-reveal-group>
{why}
    </ul>
  </div>
</section>

<section class="section flush-top" aria-labelledby="process-title">
  <div class="container">
    <div class="section-head">
      <h2 id="process-title" data-split>{split(t["p_h2"])}</h2>
      <p class="lead" data-reveal>{t["p_lead"]}</p>
    </div>
    <div class="process" data-process>
      <div class="process-line" aria-hidden="true"><span></span></div>
      <ol class="steps" data-reveal-group>
{steps}
      </ol>
    </div>
  </div>
</section>
"""
    return page(lang, "home", t["title"], t["desc"], indent(body))


# ---------------------------------------------------------------- SERVICES

FAQ = {
    "nl": [
        ("Wat kost het?", "Bij elke dienst staat een vanafprijs; een website heb je al vanaf €250. Wat het precies kost, hangt af van wat je nodig hebt. Je krijgt altijd eerst een offerte op maat, zodat je vooraf weet waar je aan toe bent."),
        ("Hoe lang duurt een project?", "Ik werk zorgvuldig en ik ben ook student, dus ik plan liever ruim dan te krap. Bij de offerte krijg je een realistische planning."),
        ("Ik weet niets van techniek. Is dat een probleem?", "Helemaal niet. Ik leg alles uit in gewone taal. Jij hoeft alleen te vertellen wat je wilt bereiken."),
        ("Hoe zorg je voor een veilige website?", "Veiligheid neem ik vanaf het begin mee: een beveiligde verbinding (HTTPS), niet meer persoonsgegevens verzamelen dan nodig, bescherming tegen spam en regelmatig onderhoud."),
        ("In welke talen kan ik contact opnemen?", "In het Nederlands, Engels, Koerdisch (Kurmancî) of Turks. Arabisch spreek en lees ik ook; mijn Modern Standaard Arabisch (fusha) is beter dan mijn spreektaal."),
        ("Je zit vol. Kan ik toch boeken?", "Ja. Stuur gewoon een aanvraag, dan kom je op de wachtlijst. Op de homepage zie je hoeveel plek er is en wanneer ik naar verwachting weer kan starten."),
    ],
    "en": [
        ("What does it cost?", "Each service shows a starting price; websites start at €250. The exact cost depends on what you need. You always get a tailored quote first, so you know where you stand before anything starts."),
        ("How long does a project take?", "I work carefully and I'm also a student, so I'd rather plan generously than too tightly. You get a realistic schedule together with the quote."),
        ("I don't know anything about technology. Is that a problem?", "Not at all. I explain everything in plain language. All you need to tell me is what you want to achieve."),
        ("How do you keep a website secure?", "I build security in from the start: a secure connection (HTTPS), collecting no more personal data than needed, spam protection and regular maintenance."),
        ("Which languages can I contact you in?", "Dutch, English, Kurdish (Kurmanji) or Turkish. I also speak and read Arabic; my Modern Standard Arabic (fusha) is better than my spoken dialect."),
        ("You're fully booked. Can I still book?", "Yes. Just send a request and you'll go on the waiting list. The home page shows how much room there is and when I expect to be able to start again."),
    ],
}


# Starting prices. Website and hourly rate are real; the others are EXAMPLES
# (worked out at about €20 an hour) to replace.
HOURLY = "€20"
PRICES = {
    "nl": {"website": ("€250", "voor 1 pagina", True), "software": ("€50", "per opdracht", False),
           "project-management": (HOURLY, "per uur", True), "research": ("€60", "per document", False),
           "print-design": ("€40", "per ontwerp", False)},
    "en": {"website": ("€250", "for a one-page site", True), "software": ("€50", "per job", False),
           "project-management": (HOURLY, "per hour", True), "research": ("€60", "per document", False),
           "print-design": ("€40", "per design", False)},
}
WEBSITE_RANGE = {"nl": "Website met 3 tot 5 pagina's: €400 tot €750.",
                 "en": "Website with 3 to 5 pages: €400 to €750."}

MAINT = {
    "nl": dict(
        id="onderhoud", param="pakket",
        h2="Onderhoud en beveiliging",
        lead="Een website is nooit helemaal af. Net zoals een auto een APK nodig heeft, heeft een website af en toe een controle nodig om veilig te blijven. Kies het pakket dat bij jou past.",
        per="per maand", badge="Mijn advies",
        plans=[
            dict(slug="basic", name="Basis", price="€10", featured=False,
                 for_="Voor een website die bijna nooit verandert.", plus="",
                 items=["Ik regel je hosting en domeinnaam, inclusief de jaarlijkse kosten",
                        "Elke maand controleer ik of je website en contactformulier goed werken",
                        "Het slotje (HTTPS) blijft actief", "Elke maand een reservekopie (back-up)",
                        "Hulp als je website het niet doet"]),
            dict(slug="standard", name="Standaard", price="€25", featured=True,
                 for_="Voor ondernemers die af en toe iets willen laten aanpassen.", plus="Alles uit Basis, plus:",
                 items=["Kleine aanpassingen, tot 1 uur per maand (bijvoorbeeld openingstijden of prijzen)",
                        "Een melding bij storing: gaat je website offline, dan weet ik het meteen",
                        "Updates, zodat zwakke plekken dicht blijven", "Spambescherming voor je contactformulier"]),
            dict(slug="complete", name="Compleet", price="€60", featured=False,
                 for_="Voor een website die belangrijk is voor je inkomsten, of waar vaak iets verandert.",
                 plus="Alles uit Standaard, plus:",
                 items=["Meer aanpassingen, tot 3 uur per maand", "Antwoord op dezelfde dag, en jouw problemen los ik als eerste op",
                        "Elke maand een kleine verbetering, bijvoorbeeld aan de snelheid of de vindbaarheid in Google",
                        "Elke week een controle en een reservekopie", "Elke maand een kort verslag in gewone taal"]),
        ],
        choose="Kies",
        why_h="Waarom verschillen de prijzen?",
        why=["Het verschil zit in hoeveel tijd en aandacht je website elke maand krijgt. Bij Basis zorg ik dat je website veilig en online blijft. Bij Standaard en Compleet pas ik ook dingen voor je aan en kijk ik vaker.",
             "Meer tijd kost meer, minder tijd kost minder. Zo betaal je alleen voor wat je echt nodig hebt.",
             f"Wil je meer laten doen dan er in je pakket past? Dan reken ik {HOURLY} per uur. Je hoort altijd vooraf hoeveel tijd het kost.",
             "Twijfel je? Vraag het gerust. Ik geef je eerlijk advies, ook als het goedkoopste pakket genoeg is."],
        pick_h="Welk pakket past bij mij?",
        pick=[("Je website verandert bijna nooit, bijvoorbeeld een website met alleen je contactgegevens.", "Basis"),
              ("Je wilt af en toe iets laten aanpassen, zoals openingstijden of prijzen.", "Standaard"),
              ("Je verdient geld via je website, of er verandert vaak iets.", "Compleet")],
        words_h="Wat betekenen deze woorden?",
        words=[("Hosting", "De plek op internet waar je website staat, zodat iedereen hem kan bekijken."),
               ("Domeinnaam", "Je webadres, zoals jouwbedrijf.nl. Die moet elk jaar verlengd worden, anders ben je hem kwijt."),
               ("Het slotje (HTTPS)", "Zorgt ervoor dat niemand kan meelezen met wat bezoekers op je website invullen. Je herkent het aan het slotje naast het webadres."),
               ("Reservekopie (back-up)", "Een kopie van je hele website. Gaat er iets mis, dan zet ik de kopie terug en is alles weer zoals het was."),
               ("Updates", "Websites bestaan uit onderdelen die af en toe verbeterd worden. Door ze bij te werken, blijven bekende zwakke plekken dicht voor inbrekers."),
               ("Spambescherming", "Houdt nepberichten van computers tegen, zodat alleen echte berichten in je mailbox komen."),
               ("Controle", "Ik kijk regelmatig of je website nog goed werkt, zodat een probleem snel gevonden wordt."),
               ("Melding bij storing", "Een programma kijkt de hele dag of je website bereikbaar is. Is hij dat niet, dan krijg ik direct een bericht.")],
        price_comment="<!-- AANPASSEN: je prijs per maand -->",
        plan_comment="<!-- AANPASSEN: pas de inhoud van de pakketten aan zoals jij wilt -->",
        note_label="Onderhoud en beveiliging:", note_link="bekijk de pakketten",
    ),
    "en": dict(
        id="maintenance", param="plan",
        h2="Maintenance and security",
        lead="A website is never completely finished. Just like a car needs regular servicing, a website needs regular check-ups to stay safe. Choose the plan that suits you.",
        per="per month", badge="My recommendation",
        plans=[
            dict(slug="basic", name="Basic", price="€10", featured=False,
                 for_="For a website that hardly ever changes.", plus="",
                 items=["I take care of your hosting and domain name, yearly costs included",
                        "A monthly check that your website and contact form work properly",
                        "The padlock (HTTPS) stays active", "A monthly backup copy of your website",
                        "Help when your website stops working"]),
            dict(slug="standard", name="Standard", price="€25", featured=True,
                 for_="For businesses that want something changed now and then.", plus="All of Basic, plus:",
                 items=["Small changes, up to 1 hour a month (such as opening hours or prices)",
                        "Downtime alerts: if your website goes offline, I know right away",
                        "Updates, so weak spots stay closed", "Spam protection for your contact form"]),
            dict(slug="complete", name="Complete", price="€60", featured=False,
                 for_="For a website your income depends on, or one that changes often.",
                 plus="All of Standard, plus:",
                 items=["More changes, up to 3 hours a month", "A reply the same day, and your problems get fixed first",
                        "A small improvement every month, for example to speed or how easily people find you on Google",
                        "A weekly check and backup", "A short monthly report in plain language"]),
        ],
        choose="Choose",
        why_h="Why do the prices differ?",
        why=["The difference is how much time and attention your website gets each month. With Basic, I keep your website safe and online. With Standard and Complete, I also make changes for you and check more often.",
             "More time costs more, less time costs less. That way you only pay for what you really need.",
             f"Need more done than your plan covers? Extra work is {HOURLY} an hour, and you always hear beforehand how long it will take.",
             "Not sure? Just ask. I'll give you honest advice, even if the cheapest plan is enough."],
        pick_h="Which plan suits me?",
        pick=[("Your website hardly ever changes, for example a website with just your contact details.", "Basic"),
              ("You want something changed now and then, such as opening hours or prices.", "Standard"),
              ("You earn money through your website, or things change often.", "Complete")],
        words_h="What do these words mean?",
        words=[("Hosting", "The place on the internet where your website lives, so everyone can visit it."),
               ("Domain name", "Your web address, such as yourbusiness.nl. It has to be renewed every year, or you lose it."),
               ("The padlock (HTTPS)", "Makes sure nobody can read along with what visitors type on your website. You can spot it by the padlock next to the web address."),
               ("Backup", "A copy of your whole website. If something goes wrong, I put the copy back and everything is as it was."),
               ("Updates", "Websites are built from parts that get improved from time to time. Keeping them up to date keeps known weak spots closed to intruders."),
               ("Spam protection", "Stops fake messages sent by computers, so only real messages reach your inbox."),
               ("Check-up", "I regularly check that your website still works, so problems are found quickly."),
               ("Downtime alerts", "A program checks all day whether your website can be reached. If it can't, I get a message straight away.")],
        price_comment="<!-- EDIT: your monthly price -->",
        plan_comment="<!-- EDIT: change what each plan includes as you like -->",
        note_label="Maintenance and security:", note_link="see the plans",
    ),
}


def maintenance_section(lang):
    m = MAINT[lang]
    contact = href(lang, "contact")
    svc_param = "dienst" if lang == "nl" else "service"
    plans = []
    for pl in m["plans"]:
        lis = "\n".join(f"          <li>{i}</li>" for i in pl["items"])
        badge = f'\n        <p class="plan-badge">{m["badge"]}</p>' if pl["featured"] else ""
        plus = f'\n        <p class="plan-plus">{pl["plus"]}</p>' if pl["plus"] else ""
        plan_url = f'{contact}?{svc_param}=maintenance&amp;{m["param"]}={pl["slug"]}'
        plan_btn = (btn(f'{m["choose"]} {pl["name"]}', plan_url) if pl["featured"]
                    else f'<a class="btn btn-secondary" href="{plan_url}">{m["choose"]} {pl["name"]}</a>')
        plans.append(f"""      <li class="plan spot{" plan-featured" if pl["featured"] else ""}">{badge}
        <h3>{pl["name"]}</h3>
        <p class="plan-for">{pl["for_"]}</p>
        {m["price_comment"]}
        <p class="plan-price"><strong>{pl["price"]}</strong> <span>{m["per"]}</span></p>{plus}
        <ul class="check-list">
{lis}
        </ul>
        {plan_btn}
      </li>""")
    plans = "\n".join(plans)
    why = "\n".join(f"        <p>{x}</p>" for x in m["why"])
    pick = "\n".join(f"          <li><span>{a}</span><strong>{b}</strong></li>" for a, b in m["pick"])
    words = "\n".join(f"        <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in m["words"])
    return f"""<section class="section section-tint" id="{m["id"]}" aria-labelledby="{m["id"]}-title">
  <div class="container">
    <div class="section-head">
      <h2 id="{m["id"]}-title" data-split>{split(m["h2"])}</h2>
      <p class="lead" data-reveal>{m["lead"]}</p>
    </div>
    {m["plan_comment"]}
    <ul class="plans" data-reveal-group>
{plans}
    </ul>

    <div class="maint-explain" data-reveal>
      <div>
        <h3>{m["why_h"]}</h3>
{why}
      </div>
      <div>
        <h3>{m["pick_h"]}</h3>
        <ul class="plan-picker">
{pick}
        </ul>
      </div>
    </div>

    <div class="glossary" data-reveal>
      <h3>{m["words_h"]}</h3>
      <dl>
{words}
      </dl>
    </div>
  </div>
</section>"""


def services(lang):
    if lang == "nl":
        t = dict(title=f"Diensten | {BRAND}",
                 desc="Websites, code en software, projectmanagement, onderzoek en documenten, posters en flyers. Betaalbaar en zorgvuldig, voor ondernemers in Noord-Brabant.",
                 h1="Diensten",
                 lead="Van website tot flyer: dit is waar ik je mee kan helpen. Elke opdracht krijgt dezelfde zorg, groot of klein. Bij elke dienst zie je een vanafprijs, en je krijgt altijd eerst een offerte op maat.",
                 from_="Vanaf",
                 price_real='<!-- AANPASSEN: je minimumprijs -->',
                 price_example='<!-- VOORBEELDPRIJS: vervang door je echte minimumprijs -->',
                 faq_h2="Veelgestelde vragen")
    else:
        t = dict(title=f"Services | {BRAND}",
                 desc="Websites, code and software, project management, research and documents, posters and flyers. Affordable and careful, for businesses in North Brabant.",
                 h1="Services",
                 lead="From websites to flyers: here's what I can help you with. Every job gets the same care, big or small. Each service shows a starting price, and you always get a tailored quote first.",
                 from_="From",
                 price_real='<!-- EDIT: your minimum price -->',
                 price_example='<!-- EXAMPLE PRICE: replace with your real minimum price -->',
                 faq_h2="Frequently asked questions")
    blocks = []
    for x in SERVICES[lang]:
        other = x["value"] == "other"
        items = ""
        if x["items"]:
            lis = "\n".join(f"          <li>{i}</li>" for i in x["items"])
            items = f"""        <ul class="check-list">
{lis}
        </ul>
"""
        price = ""
        if not other:
            amount, unit, real = PRICES[lang][x["value"]]
            price = f"""        {t["price_real"] if real else t["price_example"]}
        <p class="service-price"><span>{t["from_"]}</span> <strong>{amount}</strong> <span>{unit}</span></p>
"""
            if x["value"] == "website":
                m = MAINT[lang]
                price += f"""        <p class="service-price-note">{WEBSITE_RANGE[lang]}</p>
"""
                price += f"""        <p class="service-price-note">{m["note_label"]} <a class="text-link" href="#{m["id"]}">{m["note_link"]}</a></p>
"""
        param = "dienst" if lang == "nl" else "service"
        cls = "service service-other spot" if other else "service spot"
        cta = (btn(x["cta"], f'{href(lang, "contact")}?{param}={x["value"]}') if not other
               else f'<a class="btn btn-secondary" href="{href(lang, "contact")}?{param}={x["value"]}">{x["cta"]}</a>')
        blocks.append(f"""  <article class="{cls}" id="{x["id"]}" aria-labelledby="{x["id"]}-title" data-reveal>
    <div>
      {icon(x["value"], "service-icon")}
      <h2 id="{x["id"]}-title">{x["title"]}</h2>
      <p class="service-desc">{x["desc"]}</p>
{price}    </div>
    <div class="service-body">
{items}        <div>{cta}</div>
    </div>
  </article>""")
    svc = "\n".join(blocks)
    faq = "\n".join(
        f"""      <details>
        <summary>{q}</summary>
        <p class="faq-answer">{a}</p>
      </details>""" for q, a in FAQ[lang]
    )
    body = f"""
{page_head(t["h1"], t["lead"])}

<div class="container service-list">
{svc}
</div>

{maintenance_section(lang)}

<section class="section" aria-labelledby="faq-title">
  <div class="container">
    <div class="section-head">
      <h2 id="faq-title" data-split>{split(t["faq_h2"])}</h2>
    </div>
    <div class="faq" data-reveal-group>
{faq}
    </div>
  </div>
</section>

"""
    return page(lang, "services", t["title"], t["desc"], indent(body))


# ---------------------------------------------------------------- WORK

PROJECTS = {
    "nl": [
        dict(cat="web", shape="screen", tags=["Website"], title="Website voor een lokale starter",
             desc="Een overzichtelijke website met contactformulier, geschikt voor telefoon en computer.",
             role="Ontwerp en bouw", tools="HTML, CSS, JavaScript"),
        dict(cat="software", shape="code", tags=["Software"], title="Automatisering van administratief werk",
             desc="Een klein Python-script dat terugkerend administratief werk automatisch afhandelt.",
             role="Ontwikkeling", tools="Python"),
        dict(cat="pm", shape="board", tags=["Projectmanagement", "Vertrouwelijke klant"], title="Planning voor een winkelopening",
             desc="Een overzichtelijke planning met taken, deadlines en wie waarvoor verantwoordelijk is.",
             role="Projectmanagement", tools="Planning, Scrum-bord"),
        dict(cat="research", shape="doc", tags=["Onderzoek"], title="Marktonderzoek voor een nieuw idee",
             desc="Een onderbouwd rapport over doelgroep, concurrenten en kansen.",
             role="Onderzoek en schrijven", tools="Bronnenonderzoek, rapportage"),
        dict(cat="design", shape="poster", tags=["Drukwerk"], title="Poster en flyer voor een evenement",
             desc="Een duidelijk, betaalbaar ontwerp, klaar voor de drukker.",
             role="Ontwerp", tools="Opmaak voor print"),
        dict(cat="web pm", shape="screen", tags=["Website", "Projectmanagement"], title="Vernieuwing van een bestaande website",
             desc="Een verouderde website opnieuw opgezet: sneller, veiliger en beter leesbaar.",
             role="Projectleiding en bouw", tools="HTML, CSS, GitHub Pages"),
    ],
    "en": [
        dict(cat="web", shape="screen", tags=["Website"], title="Website for a local start-up",
             desc="A clear website with a contact form that works on phones and computers.",
             role="Design and build", tools="HTML, CSS, JavaScript"),
        dict(cat="software", shape="code", tags=["Software"], title="Automating administrative work",
             desc="A small Python script that handles recurring admin work automatically.",
             role="Development", tools="Python"),
        dict(cat="pm", shape="board", tags=["Project management", "Confidential client"], title="Planning a shop opening",
             desc="A clear schedule with tasks, deadlines and who is responsible for what.",
             role="Project management", tools="Planning, Scrum board"),
        dict(cat="research", shape="doc", tags=["Research"], title="Market research for a new idea",
             desc="A well-supported report on target audience, competitors and opportunities.",
             role="Research and writing", tools="Desk research, reporting"),
        dict(cat="design", shape="poster", tags=["Print design"], title="Poster and flyer for an event",
             desc="A clear, affordable design, ready for the printer.",
             role="Design", tools="Print layout"),
        dict(cat="web pm", shape="screen", tags=["Website", "Project management"], title="Refreshing an existing website",
             desc="An outdated website rebuilt: faster, more secure and easier to read.",
             role="Project lead and build", tools="HTML, CSS, GitHub Pages"),
    ],
}


def work(lang):
    if lang == "nl":
        t = dict(title=f"Werk | {BRAND}",
                 desc="Portfolio van Klopem. Nog in opbouw: bekijk voorbeelden van websites, software, projectmanagement, onderzoek en drukwerk.",
                 h1="Werk",
                 lead="Mijn portfolio is nog in opbouw. Hieronder zie je voorbeelden van het soort projecten waar ik je mee kan helpen.",
                 notice_b="Dit zijn voorbeelden, geen echte klantprojecten.",
                 notice="Zodra ik echte opdrachten heb afgerond, komen die hier te staan. Projecten met een geheimhoudingsafspraak toon ik anoniem.",
                 filter_label="Filter de voorbeelden",
                 filters=[("all", "Alles"), ("web", "Websites"), ("software", "Software"), ("pm", "Projectmanagement"),
                          ("research", "Onderzoek"), ("design", "Drukwerk")],
                 sample="Voorbeeld", role="Rol", tools="Middelen",
                 cta_h="Jouw project hier?",
                 cta_p="Word een van mijn eerste klanten. Je krijgt volle aandacht en een eerlijke prijs.",
                 cta_b="Vraag een offerte aan",
                 gh="Benieuwd waar ik nu aan werk? Bekijk mijn profiel op",
                 sample_comment="<!-- VOORBEELD: vervang door een echt project of verwijder dit hele <li>-blok. Zie README.md -->")
    else:
        t = dict(title=f"Work | {BRAND}",
                 desc="Klopem's portfolio. Still being built: see examples of websites, software, project management, research and print design.",
                 h1="Work",
                 lead="My portfolio is still being built. Below are examples of the kinds of projects I can help you with.",
                 notice_b="These are examples, not real client projects.",
                 notice="As soon as I finish real projects, they'll appear here. Projects under a non-disclosure agreement are shown anonymously.",
                 filter_label="Filter the examples",
                 filters=[("all", "All"), ("web", "Websites"), ("software", "Software"), ("pm", "Project management"),
                          ("research", "Research"), ("design", "Print design")],
                 sample="Example", role="Role", tools="Tools",
                 cta_h="Your project here?",
                 cta_p="Become one of my first clients. You get my full attention and a fair price.",
                 cta_b="Request a quote",
                 gh="Curious what I'm working on now? See my profile on",
                 sample_comment="<!-- SAMPLE: replace with a real project or delete this whole <li> block. See README.md -->")
    filters = "\n".join(
        f'      <button class="filter-btn" type="button" data-filter="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>'
        for v, l in t["filters"]
    )
    cards = []
    for p in PROJECTS[lang]:
        tags = f'<span class="tag tag-sample">{t["sample"]}</span>' + "".join(
            f'<span class="tag">{x}</span>' for x in p["tags"]
        )
        cards.append(f"""    {t["sample_comment"]}
    <li class="project spot" data-category="{p["cat"]}">
      <div class="project-thumb" data-shape="{p["shape"]}" aria-hidden="true"></div>
      <div class="project-body">
        <div class="project-tags">{tags}</div>
        <h2>{p["title"]}</h2>
        <p>{p["desc"]}</p>
        <dl class="project-meta">
          <dt>{t["role"]}</dt><dd>{p["role"]}</dd>
          <dt>{t["tools"]}</dt><dd>{p["tools"]}</dd>
        </dl>
      </div>
    </li>""")
    cards.append(f"""    <li class="project project-cta spot" data-category="always">
      <h2>{t["cta_h"]}</h2>
      <p>{t["cta_p"]}</p>
      {btn(t["cta_b"], href(lang, "contact"))}
    </li>""")
    cards = "\n".join(cards)
    body = f"""
{page_head(t["h1"], t["lead"])}

<section class="section flush-top">
  <div class="container">
    <div class="notice" role="note" data-reveal>
      <span class="notice-icon" aria-hidden="true">i</span>
      <p><strong>{t["notice_b"]}</strong> {t["notice"]}</p>
    </div>

    <div class="filters" role="group" aria-label="{t["filter_label"]}" data-filters data-reveal>
{filters}
    </div>
    <p class="visually-hidden" aria-live="polite" data-filter-status></p>

    <ul class="project-grid" data-reveal-group>
{cards}
    </ul>

    <p class="muted footnote">{t["gh"]} <a class="text-link" href="{GITHUB}" rel="me">GitHub</a>.</p>
  </div>
</section>
"""
    return page(lang, "work", t["title"], t["desc"], indent(body))


# ---------------------------------------------------------------- ABOUT

def about(lang):
    if lang == "nl":
        t = dict(
            title=f"Over mij | {BRAND}",
            desc=f"Maak kennis met {NAME}, de projectmanager achter Klopem uit Noord-Brabant. Beginner, perfectionist en meertalig.",
            h1="Over mij",
            lead=f"Hoi, ik ben {NAME}. Onder de naam {BRAND} help ik ondernemers met websites, code, planning, onderzoek en drukwerk.",
            prose=f"""<h2>Beginner, en daar ben ik eerlijk over</h2>
<p>Ik ben net begonnen als freelancer. Ik heb nog geen lange lijst met klanten, maar wel veel motivatie. Ik bouw graag dingen en houd mezelf graag bezig. En ik ben perfectionistisch: ik ben pas tevreden als alles klopt.</p>
<p>Dat betekent dat ik niet de snelste ben. Wel krijg je iemand die extra goed oplet, alles twee keer controleert en eerlijk zegt wat wel en niet kan.</p>
<!-- AANPASSEN: deel je dit liever niet? Pas deze alinea's aan of verwijder ze. -->
<h2>Mijn verhaal</h2>
<p>Nederlands is niet mijn eerste taal. Toen ik naar Nederland kwam, heb ik eerst de taal geleerd en ben ik daarna aan de gewone schoolroute begonnen. Op dit moment maak ik de middelbare school af en bouw ik ernaast aan {BRAND}.</p>
<p>Daardoor weet ik hoe het is om ergens helemaal opnieuw te beginnen, en hoe belangrijk het is dat iemand dingen duidelijk uitlegt. Dat probeer ik voor mijn klanten ook te doen.</p>
<h2>Voor wie ik werk</h2>
<p>Ik werk vooral voor starters en kleine ondernemers in Eindhoven en de rest van Noord-Brabant. Ook als je al wat langer meegaat en gewoon een betrouwbare, betaalbare website wilt zonder technisch gedoe, ben je bij mij aan het juiste adres.</p>
<h2>Buiten het werk</h2>
<p>Ik ga graag naar de sportschool, leer talen en verdiep me in geschiedenis. Verder houd ik van kunst en muziek, en speel ik graag videogames.</p>
<p>Wil je me eerst persoonlijk leren kennen voordat we samenwerken? Dat snap ik helemaal. <a class="text-link" href="{href(lang, "contact")}">Stuur me een bericht</a>, dan maken we kennis.</p>""",
            langs_h="Talen",
            langs=[
                ("Nederlands", "", ""),
                ("Engels", '<span lang="en">English</span>', ""),
                ("Koerdisch", '<span lang="ku">Kurdî (Kurmancî)</span>', ""),
                ("Turks", '<span lang="tr">Türkçe</span>', ""),
                ("Arabisch", '<span lang="ar" dir="rtl">العربية</span>',
                 "Spreken en lezen, niet schrijven. Mijn Modern Standaard Arabisch (fusha) is beter dan mijn spreektaal."),
            ],
            langs_lead="Ik praat met je in de taal die jij het prettigst vindt.",
            skills_h="Vaardigheden",
            skills_lead="Waar ik mee werk, en waar ik steeds beter in word.",
            skills_comment="<!-- AANPASSEN: voeg vaardigheden toe of haal ze weg (elk <li>-blok is er een) -->",
            skills=[("HTML", "HTML", "Structuur van websites"), ("CSS", "CSS", "Vormgeving"),
                    ("JS", "JavaScript", "Interactie"), ("PY", "Python", "Automatisering"),
                    ("GIT", "Git en GitHub", "Versiebeheer"), ("@website", "Responsive webdesign", "Van telefoon tot computer"),
                    ("@lock", "Webbeveiliging (basis)", "HTTPS, spam en privacy"), ("@project-management", "Projectplanning", "Agile en Scrum"),
                    ("@research", "Onderzoek en rapportage", "Helder opgeschreven"), ("@print-design", "Ontwerp voor drukwerk", "Posters en flyers")],
            facts_h="In het kort",
            facts=[("Bedrijfsnaam", BRAND), ("Rol", "Projectmanager"), ("Regio", "Noord-Brabant, Nederland"),
                   ("Opleiding", "Middelbare school (bezig)")],
        )
    else:
        t = dict(
            title=f"About | {BRAND}",
            desc=f"Meet {NAME}, the project manager behind Klopem in North Brabant, the Netherlands. Beginner, perfectionist and multilingual.",
            h1="About me",
            lead=f"Hi, I'm {NAME}. Under the name {BRAND}, I help businesses with websites, code, planning, research and print design.",
            prose=f"""<h2>A beginner, and honest about it</h2>
<p>I've only just started as a freelancer. I don't have a long list of clients yet, but I do have plenty of motivation. I love building things and keeping myself busy. And I'm a perfectionist: I'm only happy when everything is right.</p>
<p>That means I'm not the fastest. What you do get is someone who pays extra attention, checks everything twice and tells you honestly what is and isn't possible.</p>
<!-- EDIT: rather not share this? Change or delete these paragraphs. -->
<h2>My story</h2>
<p>Dutch isn't my first language. When I came to the Netherlands, I first learned the language and then started the regular school curriculum. Right now I'm finishing secondary school and building {BRAND} alongside it.</p>
<p>Because of that, I know what it's like to start over somewhere completely new, and how much it matters when someone explains things clearly. That's what I try to do for my clients too.</p>
<h2>Who I work for</h2>
<p>I mainly work for start-ups and small business owners in Eindhoven and the rest of North Brabant. If you've been around a while and simply want a reliable, affordable website without the technical hassle, you're in the right place.</p>
<h2>Outside of work</h2>
<p>I like going to the gym, learning languages and reading up on history. I also love art and music, and I enjoy playing video games.</p>
<p>Would you like to get to know me personally before we work together? I completely understand. <a class="text-link" href="{href(lang, "contact")}">Send me a message</a> and we'll get acquainted.</p>""",
            langs_h="Languages",
            langs=[
                ("Dutch", '<span lang="nl">Nederlands</span>', ""),
                ("English", "", ""),
                ("Kurdish", '<span lang="ku">Kurdî (Kurmancî)</span>', ""),
                ("Turkish", '<span lang="tr">Türkçe</span>', ""),
                ("Arabic", '<span lang="ar" dir="rtl">العربية</span>',
                 "Speaking and reading, not writing. My Modern Standard Arabic (fusha) is better than my spoken dialect."),
            ],
            langs_lead="I'll talk to you in whichever language suits you best.",
            skills_h="Skills",
            skills_lead="What I work with, and keep getting better at.",
            skills_comment="<!-- EDIT: add or remove skills (each <li> block is one) -->",
            skills=[("HTML", "HTML", "Structure of websites"), ("CSS", "CSS", "Styling"),
                    ("JS", "JavaScript", "Interaction"), ("PY", "Python", "Automation"),
                    ("GIT", "Git and GitHub", "Version control"), ("@website", "Responsive web design", "From phone to computer"),
                    ("@lock", "Web security (basics)", "HTTPS, spam and privacy"), ("@project-management", "Project planning", "Agile and Scrum"),
                    ("@research", "Research and reporting", "Clearly written"), ("@print-design", "Print design", "Posters and flyers")],
            facts_h="At a glance",
            facts=[("Business name", BRAND), ("Role", "Project manager"), ("Region", "North Brabant, the Netherlands"),
                   ("Education", "Secondary school (in progress)")],
        )
    tile_styles = ["tile-red", "tile-white", "tile-black"]
    langs = "\n".join(
        f"""      <li class="tile spot">
        <span class="tile-icon {cls}" aria-hidden="true">{code}</span>
        <span class="tile-name">{name}</span>
        <span class="tile-value">{value}</span>
      </li>""" for code, cls, name, value in LANG_TILES[lang]
    )
    lang_note = " ".join(c for a, b, c in t["langs"] if c)
    skills = []
    for n, (mark, name, value) in enumerate(t["skills"]):
        inner = icon(mark[1:]) if mark.startswith("@") else mark
        skills.append(f"""      <li class="tile spot">
        <span class="tile-icon {tile_styles[n % 3]}" aria-hidden="true">{inner}</span>
        <span class="tile-name">{name}</span>
        <span class="tile-value">{value}</span>
      </li>""")
    skills = "\n".join(skills)
    facts = "\n".join(
        f"""          <div><dt>{a}</dt><dd>{b}</dd></div>""" for a, b in t["facts"]
    )
    body = f"""
{page_head(t["h1"], t["lead"])}

<section class="section flush-top">
  <div class="container about-grid">
    <div class="prose" data-reveal>
{textwrap.indent(t["prose"], "      ")}
    </div>
    <aside>
      <div class="fact-card" data-reveal>
        <h2>{t["facts_h"]}</h2>
        <dl class="contact-facts">
{facts}
        </dl>
      </div>
    </aside>
  </div>
</section>

<section class="section flush-top" aria-labelledby="langs-title">
  <div class="container">
    <div class="split-head">
      <h2 id="langs-title" data-split>{split(t["langs_h"])}</h2>
      <p class="lead" data-reveal>{t["langs_lead"]}</p>
    </div>
    <ul class="tiles" data-reveal-group>
{langs}
    </ul>
    <p class="tiles-note" data-reveal>{lang_note}</p>
  </div>
</section>

<section class="section flush-top" aria-labelledby="skills-title">
  <div class="container">
    <div class="split-head">
      <h2 id="skills-title" data-split>{split(t["skills_h"])}</h2>
      <p class="lead" data-reveal>{t["skills_lead"]}</p>
    </div>
    {t["skills_comment"]}
    <ul class="tiles" data-reveal-group>
{skills}
    </ul>
  </div>
</section>
"""
    return page(lang, "about", t["title"], t["desc"], indent(body))


# ---------------------------------------------------------------- CONTACT

def contact(lang):
    s = SERVICES[lang]
    if lang == "nl":
        t = dict(
            title=f"Contact | {BRAND}",
            desc="Neem contact op met Klopem voor een offerte. Mail of vul het formulier in; je krijgt binnen een dag antwoord.",
            h1="Laten we het over je project hebben.",
            lead="Vul het formulier in of stuur een e-mail. Ik reageer zo snel mogelijk, altijd binnen een dag.",
            email_h="E-mail", copy="Kopieer e-mailadres",
            facts_h="Goed om te weten",
            facts=[("Reactietijd", "Zo snel mogelijk, altijd binnen een dag"),
                   ("Talen", 'Nederlands, English, <span lang="ku">Kurdî</span>, <span lang="tr">Türkçe</span>, <span lang="ar" dir="rtl">العربية</span>'),
                   ("Regio", "Noord-Brabant, Nederland. Mijn adres deel ik na het eerste contact."),
                   ("GitHub", f'<a class="text-link" href="{GITHUB}" rel="me">github.com/klopem</a>')],
            form_h="Stuur een bericht",
            form_intro="Alle velden zijn verplicht, behalve als er \u201coptioneel\u201d bij staat.",
            subject=f"Nieuwe aanvraag via de {BRAND}-website",
            name="Naam", email="E-mailadres", company="Bedrijf of organisatie", optional="(optioneel)",
            service="Waar kan ik je mee helpen?", service_ph="Kies een dienst",
            start="Wanneer wil je starten?", start_ph="Maak een keuze",
            starts=[("asap", "Zo snel mogelijk"), ("within-a-month", "Binnen een maand"),
                    ("1-3-months", "Over 1 tot 3 maanden"), ("later", "Later, ik wil alvast boeken"),
                    ("not-sure", "Weet ik nog niet")],
            language="In welke taal wil je contact?", language_ph="Maak een keuze",
            message="Je bericht",
            message_hint="Vertel kort wat je zoekt en wat je al hebt, bijvoorbeeld een logo of een oude website.",
            submit="Verstuur bericht",
            privacy=f'Je gegevens gebruik ik alleen om op je bericht te reageren. Lees meer in de <a href="{href(lang, "privacy")}">privacyverklaring</a>.',
            setup_comment="""<!--
  FORMULIER INSTELLEN (eenmalig, gratis):
  1. Ga naar https://web3forms.com en vul je e-mailadres in bij "Create your Access Key".
  2. Je krijgt een "access key" per e-mail (een lange code).
  3. Vervang hieronder YOUR_ACCESS_KEY_HERE door die code. Doe hetzelfde in en/contact.html.
  Zie README.md voor uitleg. Tot die tijd biedt het formulier bezoekers aan om via hun eigen e-mail te versturen.
-->""",
        )
        langs = [("Nederlands", "Nederlands"), ("English", "English"), ("Kurdî (Kurmancî)", "Kurdî (Kurmancî)"),
                 ("Türkçe", "Türkçe"), ("العربية", "العربية")]
    else:
        t = dict(
            title=f"Contact | {BRAND}",
            desc="Contact Klopem for a quote. Email or fill in the form; you'll hear back within a day.",
            h1="Let's talk about your project.",
            lead="Fill in the form or send an email. I reply as fast as I can, always within a day.",
            email_h="Email", copy="Copy email address",
            facts_h="Good to know",
            facts=[("Reply time", "As fast as I can, always within a day"),
                   ("Languages", '<span lang="nl">Nederlands</span>, English, <span lang="ku">Kurdî</span>, <span lang="tr">Türkçe</span>, <span lang="ar" dir="rtl">العربية</span>'),
                   ("Region", "North Brabant, the Netherlands. I share my address after we first get in touch."),
                   ("GitHub", f'<a class="text-link" href="{GITHUB}" rel="me">github.com/klopem</a>')],
            form_h="Send a message",
            form_intro="All fields are required unless marked \u201coptional\u201d.",
            subject=f"New enquiry via the {BRAND} website (English)",
            name="Name", email="Email address", company="Company or organisation", optional="(optional)",
            service="What can I help you with?", service_ph="Choose a service",
            start="When would you like to start?", start_ph="Choose an option",
            starts=[("asap", "As soon as possible"), ("within-a-month", "Within a month"),
                    ("1-3-months", "In 1 to 3 months"), ("later", "Later, I'd like to book ahead"),
                    ("not-sure", "Not sure yet")],
            language="Which language would you like to use?", language_ph="Choose an option",
            message="Your message",
            message_hint="Tell me briefly what you're looking for and what you already have, such as a logo or an old website.",
            submit="Send message",
            privacy=f'I only use your details to reply to your message. Read more in the <a href="{href(lang, "privacy")}">privacy notice</a>.',
            setup_comment="""<!--
  FORM SETUP (one-time, free):
  1. Go to https://web3forms.com and enter your email under "Create your Access Key".
  2. You'll receive an "access key" by email (a long code).
  3. Replace YOUR_ACCESS_KEY_HERE below with that code. Do the same in contact.html (Dutch page).
  See README.md for details. Until then, the form offers visitors to send via their own email app.
-->""",
        )
        langs = [("Nederlands", "Nederlands"), ("English", "English"), ("Kurdî (Kurmancî)", "Kurdî (Kurmancî)"),
                 ("Türkçe", "Türkçe"), ("العربية", "العربية")]

    facts = "\n".join(f"          <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in t["facts"])
    opts = [(x["value"], x["title"].rstrip("?")) for x in s]
    opts.insert(1, ("maintenance", MAINT[lang]["h2"]))
    svc_opts = "\n".join(f'            <option value="{v}">{l}</option>' for v, l in opts)
    start_opts = "\n".join(f'            <option value="{v}">{l}</option>' for v, l in t["starts"])
    rtl = ' dir="rtl"'
    lang_opts = "\n".join(
        f'            <option value="{v}"{rtl if v == "العربية" else ""}>{l}</option>' for v, l in langs
    )
    body = f"""
{page_head(t["h1"], t["lead"])}

<section class="section flush-top" aria-label="{t["form_h"]}">
  <div class="container contact-grid">
    <div class="contact-aside" data-reveal-group>
      <div class="contact-card">
        <h2>{t["email_h"]}</h2>
        <a class="email-big" href="mailto:{EMAIL}">{EMAIL}</a>
        <div>
          <button class="copy-btn" type="button" data-copy-email="{EMAIL}" hidden><span data-copy-label>{t["copy"]}</span></button>
          <p class="visually-hidden" aria-live="polite" data-copy-status></p>
        </div>
      </div>
{textwrap.indent(board(lang, compact=True), "      ")}
      <div class="contact-card">
        <h2>{t["facts_h"]}</h2>
        <dl class="contact-facts">
{facts}
        </dl>
      </div>
    </div>

    <div class="contact-form-wrap" data-reveal>
      {textwrap.indent(t["setup_comment"], "      ").lstrip()}
      <form class="form" action="https://api.web3forms.com/submit" method="POST" data-contact-form data-email="{EMAIL}" aria-labelledby="form-title">
        <input type="hidden" name="access_key" value="{ACCESS_KEY}">
        <input type="hidden" name="subject" value="{t["subject"]}">
        <input type="hidden" name="from_name" value="{BRAND} website">
        <input type="hidden" name="availability" value="">
        <input type="checkbox" name="botcheck" class="hp-field" tabindex="-1" aria-hidden="true">

        <div>
          <h2 id="form-title">{t["form_h"]}</h2>
          <p class="muted small form-intro">{t["form_intro"]}</p>
        </div>

        <p class="form-waitlist" data-av-waitlist hidden></p>

        <div class="form-row">
          <div class="field">
            <label for="f-name">{t["name"]}</label>
            <input id="f-name" name="name" type="text" autocomplete="name" maxlength="100" required aria-describedby="f-name-error">
            <p class="field-error" id="f-name-error"></p>
          </div>
          <div class="field">
            <label for="f-email">{t["email"]}</label>
            <input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" maxlength="254" required aria-describedby="f-email-error">
            <p class="field-error" id="f-email-error"></p>
          </div>
        </div>

        <div class="field">
          <label for="f-company">{t["company"]} <span class="optional">{t["optional"]}</span></label>
          <input id="f-company" name="company" type="text" autocomplete="organization" maxlength="150">
        </div>

        <div class="form-row">
          <div class="field">
            <label for="f-service">{t["service"]}</label>
            <select id="f-service" name="service" required aria-describedby="f-service-error">
            <option value="">{t["service_ph"]}</option>
{svc_opts}
            </select>
            <p class="field-error" id="f-service-error"></p>
          </div>
          <div class="field">
            <label for="f-start">{t["start"]} <span class="optional">{t["optional"]}</span></label>
            <select id="f-start" name="start">
            <option value="">{t["start_ph"]}</option>
{start_opts}
            </select>
          </div>
        </div>

        <div class="field">
          <label for="f-language">{t["language"]} <span class="optional">{t["optional"]}</span></label>
          <select id="f-language" name="language">
            <option value="">{t["language_ph"]}</option>
{lang_opts}
          </select>
        </div>

        <div class="field">
          <label for="f-message">{t["message"]}</label>
          <p class="field-hint" id="f-message-hint">{t["message_hint"]}</p>
          <textarea id="f-message" name="message" rows="6" maxlength="5000" required aria-describedby="f-message-hint f-message-error"></textarea>
          <p class="field-error" id="f-message-error"></p>
        </div>

        <div class="form-foot">
          <p class="form-status" data-form-status role="status" aria-live="polite" tabindex="-1"></p>
          <button class="btn btn-primary" type="submit"><span data-submit-label>{t["submit"]}</span><span class="btn-icon" aria-hidden="true">{ARROW}</span></button>
          <p class="form-privacy">{t["privacy"]}</p>
        </div>
      </form>
    </div>
  </div>
</section>
"""
    return page(lang, "contact", t["title"], t["desc"], indent(body))


# ---------------------------------------------------------------- PRIVACY

def privacy(lang):
    if lang == "nl":
        title = f"Privacyverklaring | {BRAND}"
        desc = "Hoe Klopem omgaat met je gegevens als je contact opneemt via deze website."
        h1 = "Privacyverklaring"
        lead = f"Laatst bijgewerkt: {UPDATED_NL}"
        content = f"""<!-- AANPASSEN: dit is een eenvoudig startpunt, geen juridisch advies. Lees het na en pas het aan waar nodig. -->
<p>Ik vind het belangrijk dat je weet wat er met je gegevens gebeurt. Daarom leg ik het hier in gewone taal uit.</p>
<h2>Wie ben ik?</h2>
<p>Deze website is van {BRAND} ({NAME}), gevestigd in Noord-Brabant, Nederland. Vragen over privacy? Mail naar <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Welke gegevens ontvang ik?</h2>
<p>Als je het contactformulier invult of me mailt, ontvang ik:</p>
<ul>
  <li>je naam en e-mailadres;</li>
  <li>wat je verder zelf invult: bedrijfsnaam, dienst, gewenst startmoment, voorkeurstaal en je bericht.</li>
</ul>
<h2>Waarvoor gebruik ik ze?</h2>
<p>Alleen om op je bericht te reageren en, als we gaan samenwerken, om de opdracht uit te voeren. Ik verkoop je gegevens niet en gebruik ze niet voor reclame.</p>
<h2>Wie helpt daarbij?</h2>
<ul>
  <li><strong>Web3Forms</strong> verstuurt de berichten uit het contactformulier naar mijn e-mail.</li>
  <li><strong>Gmail (Google)</strong> is mijn e-maildienst.</li>
  <li><strong>GitHub Pages</strong> host deze website. GitHub kan voor beveiliging technische gegevens verwerken, zoals je IP-adres.</li>
</ul>
<h2>Hoe lang bewaar ik je gegevens?</h2>
<!-- AANPASSEN: kies zelf hoe lang je berichten bewaart. -->
<p>Niet langer dan nodig. Gaan we niet samenwerken, dan verwijder ik je bericht uiterlijk een jaar na ons laatste contact.</p>
<h2>Cookies</h2>
<!-- AANPASSEN: voeg je later bezoekersstatistieken toe, pas dit dan aan. -->
<p>Deze website gebruikt geen cookies en geen trackers.</p>
<h2>Jouw rechten</h2>
<p>Je mag altijd vragen welke gegevens ik van je heb, en ze laten aanpassen of verwijderen. Mail daarvoor naar <a href="mailto:{EMAIL}">{EMAIL}</a>. Ben je het niet eens met hoe ik met je gegevens omga? Dan kun je een klacht indienen bij de Autoriteit Persoonsgegevens.</p>"""
    else:
        title = f"Privacy notice | {BRAND}"
        desc = "How Klopem handles your details when you get in touch through this website."
        h1 = "Privacy notice"
        lead = f"Last updated: {UPDATED_EN}"
        content = f"""<!-- EDIT: this is a simple starting point, not legal advice. Read it through and adjust where needed. -->
<p>I think it's important that you know what happens to your details, so here it is in plain language.</p>
<h2>Who am I?</h2>
<p>This website belongs to {BRAND} ({NAME}), based in North Brabant, the Netherlands. Questions about privacy? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>What details do I receive?</h2>
<p>When you fill in the contact form or email me, I receive:</p>
<ul>
  <li>your name and email address;</li>
  <li>anything else you fill in: company name, service, preferred start, preferred language and your message.</li>
</ul>
<h2>What do I use them for?</h2>
<p>Only to reply to your message and, if we work together, to carry out the job. I don't sell your details and I don't use them for advertising.</p>
<h2>Who helps with this?</h2>
<ul>
  <li><strong>Web3Forms</strong> forwards messages from the contact form to my email.</li>
  <li><strong>Gmail (Google)</strong> is my email provider.</li>
  <li><strong>GitHub Pages</strong> hosts this website. GitHub may process technical data such as your IP address for security.</li>
</ul>
<h2>How long do I keep your details?</h2>
<!-- EDIT: choose how long you keep messages. -->
<p>No longer than necessary. If we don't end up working together, I delete your message no later than one year after our last contact.</p>
<h2>Cookies</h2>
<!-- EDIT: if you add visitor statistics later, update this. -->
<p>This website uses no cookies and no trackers.</p>
<h2>Your rights</h2>
<p>You can always ask which details I have about you, and have them corrected or deleted. Just email <a href="mailto:{EMAIL}">{EMAIL}</a>. Unhappy with how I handle your details? You can file a complaint with the Dutch Data Protection Authority (Autoriteit Persoonsgegevens).</p>"""
    body = f"""
{page_head(h1, lead)}

<section class="section flush-top">
  <div class="container legal" data-reveal>
{textwrap.indent(content, "    ")}
  </div>
</section>
"""
    return page(lang, "privacy", title, desc, indent(body))


# ---------------------------------------------------------------- 404

# The 404 page has its own built-in style and script on purpose: GitHub Pages can show it
# at any address (e.g. /All-Bout-Me/some/missing/page), where relative links to the
# stylesheet would break. Its security policy allows exactly these two by fingerprint,
# which is worked out below, so edit them here and run the generator again.
STYLE_404 = """
    :root { --bg:#0b0b0c; --surface:#141416; --ink:#f5f5f7; --soft:#a6a6ab; --line:#26262a; --red:#c8102e; --red-hover:#e01b3c; }
    * { box-sizing: border-box; }
    body { margin:0; min-height:100vh; display:grid; place-items:center; padding:2rem 1.25rem;
      background:var(--bg); color:var(--ink); font-size:1.125rem; line-height:1.6;
      font-family:-apple-system, BlinkMacSystemFont, "SF Pro Text", Inter, "Segoe UI", Roboto, Arial, sans-serif; }
    body::before { content:""; position:fixed; inset:-20% -10% auto; height:70vh; pointer-events:none;
      background:radial-gradient(50% 60% at 50% 0%, rgb(200 16 46 / .28), transparent 70%); }
    main { position:relative; width:100%; max-width:42rem; }
    .mark { display:inline-grid; place-items:center; width:48px; height:48px; border-radius:50%;
      background:var(--red); color:#fff; font-weight:800; font-size:.85rem; letter-spacing:.02em; }
    .code { display:block; margin-top:1.5rem; font-size:clamp(5rem, 3rem + 12vw, 9.5rem); font-weight:800;
      line-height:.9; letter-spacing:-.06em; color:var(--red); }
    h1 { margin:1.25rem 0 0; font-size:clamp(2rem, 1.4rem + 2.6vw, 3.25rem); line-height:1.05; letter-spacing:-.035em; }
    p { margin:1rem 0 0; color:var(--soft); }
    .en { margin-top:2rem; padding-top:1.5rem; border-top:1px solid var(--line); }
    .en h2 { margin:0; font-size:1.375rem; letter-spacing:-.015em; color:var(--ink); }
    .btns { display:flex; flex-wrap:wrap; gap:.75rem; margin-top:2rem; }
    a.btn { display:inline-flex; align-items:center; gap:.9rem; min-height:52px; padding:.45rem .45rem .45rem 1.5rem;
      border-radius:999px; font-weight:600; text-decoration:none; background:var(--red); color:#fff;
      box-shadow:0 10px 30px -10px rgb(200 16 46 / .7); transition:background-color .25s ease; }
    a.btn:hover { background:var(--red-hover); }
    a.btn svg { box-sizing:content-box; width:16px; height:16px; padding:12px; border-radius:50%; background:var(--ink);
      color:var(--red); transition:transform .35s cubic-bezier(.2,.8,.2,1); }
    a.btn:hover svg { transform:rotate(-45deg); }
    a.btn.alt { padding:.8rem 1.6rem; background:transparent; color:var(--ink); border:1.5px solid #6b6b72; box-shadow:none; }
    a.btn.alt:hover { border-color:var(--ink); }
    a:focus-visible { outline:3px solid var(--red); outline-offset:3px; }
    @media (prefers-reduced-motion: no-preference) {
      main > * { animation:rise .8s cubic-bezier(.2,.8,.2,1) both; }
      main > :nth-child(2) { animation-delay:.08s; } main > :nth-child(3) { animation-delay:.16s; }
      main > :nth-child(4) { animation-delay:.24s; } main > :nth-child(5) { animation-delay:.32s; }
      main > :nth-child(6) { animation-delay:.4s; }
      @keyframes rise { from { opacity:0; transform:translateY(24px); } }
    }
  """
SCRIPT_404 = """
    // Works out the site's base address, so the buttons also work when the
    // site lives in a sub-folder like username.github.io/All-Bout-Me/.
    (function () {
      function apply(base) {
        document.querySelectorAll("[data-home]").forEach(function (a) {
          a.href = base + (a.getAttribute("data-home") || "");
        });
      }
      var first = location.pathname.split("/")[1];
      if (!first || first.indexOf(".") !== -1 || !window.fetch) return apply("/");
      // Check whether the first folder is the site's root (a project site such
      // as /All-Bout-Me/) by looking for a file that only exists there.
      var candidate = "/" + first + "/";
      fetch(candidate + "assets/js/availability.js", { method: "HEAD" })
        .then(function (res) { apply(res.ok ? candidate : "/"); })
        .catch(function () { apply("/"); });
    })();
  """


def sha256(text):
    return base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()


def not_found():
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <!-- Generated by tools/build.py: edit STYLE_404 and SCRIPT_404 there, not here.
       The security policy allows only the exact <style> and <script> below (by fingerprint). -->
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'sha256-{sha256(STYLE_404)}'; script-src 'sha256-{sha256(SCRIPT_404)}'; connect-src 'self'; base-uri 'none'; form-action 'none'">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pagina niet gevonden | {BRAND}</title>
  <meta name="robots" content="noindex">
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0b0b0c">
  <style>{STYLE_404}</style>
</head>
<body>
  <main>
    <span class="mark" aria-hidden="true">{INITIALS}</span>
    <span class="code" aria-hidden="true">404</span>
    <h1>Deze pagina bestaat niet (meer).</h1>
    <p>Misschien is de link verouderd of zit er een typfout in het adres. Geen zorgen: via de homepage vind je alles terug.</p>
    <div class="en" lang="en">
      <h2>This page doesn't exist (anymore).</h2>
      <p>The link may be outdated, or there may be a typo in the address. Head to the home page to find your way.</p>
    </div>
    <div class="btns">
      <a class="btn" href="/" data-home>Naar de homepage{ARROW}</a>
      <a class="btn alt" href="/en/index.html" data-home="en/index.html" lang="en">Go to the home page</a>
    </div>
  </main>
  <script>{SCRIPT_404}</script>
</body>
</html>
"""


# ---------------------------------------------------------------- write

BUILDERS = {"home": home, "services": services, "work": work, "about": about, "contact": contact, "privacy": privacy}

for key, fn in BUILDERS.items():
    for lang in ("nl", "en"):
        path = os.path.join(OUT, PAGES[key][lang])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fn(lang))
        print("wrote", PAGES[key][lang])

with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(not_found())
print("wrote 404.html")
