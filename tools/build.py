#!/usr/bin/env python3
"""Generates the 12 HTML pages of the Klopem site (Dutch and English).

Edit the texts and settings in this file, then run from the repository folder:

    python3 tools/build.py

The pages are written next to this "tools" folder, together with 404.html and small
forwarding pages for old addresses (werk.html, over-mij.html).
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
# The one small script inside each page's <head>. It marks that JavaScript works ("js"),
# so the phone menu folds away before the page shows instead of after.
# The security policy allows exactly this script by its fingerprint (JS_HASH), worked out here.
INLINE_JS = 'document.documentElement.classList.add("js");'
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
    "contact": {"nl": "contact.html", "en": "en/contact.html"},
    "privacy": {"nl": "privacy.html", "en": "en/privacy.html"},
}

# Old addresses that still work: they send visitors on to the new place.
REDIRECTS = {
    "werk.html": ("nl", "services", ""),
    "en/work.html": ("en", "services", ""),
    "over-mij.html": ("nl", "home", "#over-mij"),
    "en/about.html": ("en", "home", "#about"),
}

# Sections of the home page, with their address (#...) per language.
HOME_IDS = {
    "nl": {"services": "diensten", "about": "over-mij", "langs": "talen", "process": "werkwijze"},
    "en": {"services": "services", "about": "about", "langs": "languages", "process": "process"},
}

# Top bar: (key, label, page, section on that page)
NAV = {
    "nl": [("home", "Home", "home", ""), ("services", "Diensten", "services", ""), ("about", "Over mij", "home", "about")],
    "en": [("home", "Home", "home", ""), ("services", "Services", "services", ""), ("about", "About", "home", "about")],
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
        "og_alt": "ontwikkelaar en projectmanager in Noord-Brabant",
        "role": "Ontwikkelaar en projectmanager",
        "region_short": "Noord-Brabant",
        "card_label": f"Visitekaartje van {NAME}",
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
        "og_alt": "developer and project manager in North Brabant",
        "role": "Developer and project manager",
        "region_short": "North Brabant",
        "card_label": f"Business card of {NAME}",
    },
}


def href(from_lang, page, to_lang=None, frag=""):
    """Relative link from a page in `from_lang` to `page` in `to_lang`."""
    to_lang = to_lang or from_lang
    target = PAGES[page][to_lang]
    if from_lang == "en":
        target = target[3:] if target.startswith("en/") else "../" + target
    return target + frag


def home_link(lang, section, current):
    """Link to a section of the home page; just "#section" when already on it."""
    frag = "#" + HOME_IDS[lang][section]
    return frag if current == "home" else href(lang, "home", frag=frag)


def asset(lang, path):
    return ("../" if lang == "en" else "") + "assets/" + path


# ---------------------------------------------------------------- small building blocks

def btn(label, url, kind="primary", label_attr=""):
    """A rounded button: "primary" (wine red) or "secondary" (outline)."""
    return f'<a class="btn btn-{kind}" href="{url}"><span{label_attr}>{label}</span></a>'


def text_link(label, url):
    return f'<a class="text-link" href="{url}">{label}</a>'


def hero_lines(lines):
    """The big hero heading, one line per item. Each line rises into view once when the
    page opens. Screen readers read the plain sentence."""
    plain = " ".join(lines)
    spans = "".join(f'<span class="line"><span>{x}</span></span>' for x in lines)
    return f'<span class="visually-hidden">{plain}</span><span class="lines" aria-hidden="true">{spans}</span>'


def page_head(h1, lead):
    return f"""<section class="page-head" aria-labelledby="page-title">
  <div class="container">
    <h1 id="page-title">{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>"""


def name_card(lang, cls="name-card"):
    """The business card in the hero (and, smaller, in the menu preview)."""
    u = UI[lang]
    return f"""<div class="{cls}" role="group" aria-label="{u["card_label"]}">
  <div class="card-top">
    <span class="card-mark" aria-hidden="true">{INITIALS}</span>
    <span class="card-brand">{BRAND}</span>
  </div>
  <div class="card-body">
    <p class="card-name">{NAME}</p>
    <p class="card-role">{u["role"]}</p>
  </div>
  <div class="card-foot">
    <span>{u["region_short"]}</span>
    <span>{EMAIL}</span>
  </div>
</div>"""


# What shows when you hover over the top bar (computers only).
PREVIEW = {
    "nl": dict(
        home=[("services", "Waar ik je mee help", "Zes diensten, van website tot flyer"),
              ("about", "Over mij", "Wie ik ben en hoe ik werk"),
              ("langs", "In jouw taal", "Contact in vijf talen"),
              ("process", "Zo werken we samen", "Vijf duidelijke stappen")],
        about_line="Beginner, en daar ben ik eerlijk over. Ik ben pas tevreden als alles klopt.",
        about_link="Lees mijn verhaal",
        contact_line="Vertel kort wat je zoekt. Mail me of vul het formulier in.",
        contact_btn="Vraag een offerte aan",
        from_="Vanaf",
    ),
    "en": dict(
        home=[("services", "What I can help with", "Six services, from websites to flyers"),
              ("about", "About me", "Who I am and how I work"),
              ("langs", "In your language", "Contact in five languages"),
              ("process", "How we'll work together", "Five clear steps")],
        about_line="A beginner, and honest about it. I'm only happy when everything is right.",
        about_link="Read my story",
        contact_line="Tell me briefly what you're looking for. Email me or fill in the form.",
        contact_btn="Request a quote",
        from_="From",
    ),
}


def nav_preview(lang, current):
    """Preview panels under the top bar. Mouse only and hidden from screen readers:
    every link in them is also in the menu or on the page."""
    p = PREVIEW[lang]
    home_items = "\n".join(
        f'          <a class="pv-item" href="{home_link(lang, key, current)}" tabindex="-1"><strong>{h}</strong><span>{d}</span></a>'
        for key, h, d in p["home"]
    )
    svc = []
    for i, (sid, title, price) in enumerate(service_index(lang), 1):
        svc.append(f'          <a class="pv-item" href="{href(lang, "services", frag="#" + sid)}" tabindex="-1">'
                   f'<span class="pv-num">{i:02d}</span><strong>{title}</strong><span>{p["from_"]} {price}</span></a>')
    svc = "\n".join(svc)
    return f"""      <div class="nav-preview" aria-hidden="true" data-nav-preview>
        <div class="pv-pane pv-home" data-pane="home">
{home_items}
        </div>
        <div class="pv-pane pv-services" data-pane="services">
{svc}
        </div>
        <div class="pv-pane pv-about" data-pane="about">
{textwrap.indent(name_card(lang, "name-card name-card-mini"), "          ")}
          <div class="pv-text">
            <p>{p["about_line"]}</p>
            <a class="text-link" href="{home_link(lang, "about", current)}" tabindex="-1">{p["about_link"]}</a>
          </div>
        </div>
        <div class="pv-pane pv-contact" data-pane="contact">
          <div class="pv-text">
            <p class="pv-email">{EMAIL}</p>
            <p>{p["contact_line"]}</p>
          </div>
          <a class="btn btn-primary" href="{href(lang, "contact")}" tabindex="-1"><span>{p["contact_btn"]}</span></a>
        </div>
      </div>"""


def header(lang, current):
    u = UI[lang]
    items = []
    for key, label, page_key, section in NAV[lang]:
        url = home_link(lang, section, current) if section else href(lang, page_key)
        cur = ' aria-current="page"' if key == current else ""
        items.append(f'            <li><a href="{url}" data-preview="{key}"{cur}>{label}</a></li>')
    other = "en" if lang == "nl" else "nl"
    items.append(
        f'            <li class="nav-lang"><a href="{href(lang, current, other)}" hreflang="{u["lang_code"]}" lang="{u["lang_code"]}" title="{u["lang_label"]}">{u["lang_link"]}</a></li>'
    )
    cur = ' aria-current="page"' if current == "contact" else ""
    items.append(f'            <li class="nav-cta"><a class="btn btn-primary" href="{href(lang, "contact")}" data-preview="contact"{cur}><span>{u["contact"]}</span></a></li>')
    nav_items = "\n".join(items)
    return f"""  <a class="skip-link" href="#main">{u["skip"]}</a>

  <header class="site-header" data-header>
    <div class="container">
      <div class="header-bar">
        <a class="brand" href="{href(lang, "home")}" aria-label="{u["home_label"]}">
          <span class="brand-mark" aria-hidden="true">{INITIALS}</span>
          <span class="brand-name">{BRAND}</span>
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
{nav_preview(lang, current)}
    </div>
  </header>
"""


FOOTER_TEXT = {
    "nl": dict(title="Laten we samenwerken.",
               text="Vertel kort wat je zoekt. Ik antwoord in het Nederlands, Engels, Koerdisch, Turks of Arabisch.",
               button="Vraag een offerte aan", email_btn="Stuur een e-mail",
               av_h="Beschikbaarheid", av_label="Beschikbaar", unit="klanten", of="van",
               av_status="Er is plek voor je project. Nieuwe opdrachten kunnen direct starten.",
               pages="Pagina's", contact="Contact", lang_h="Taal", kvk="KvK"),
    "en": dict(title="Let's work together.",
               text="Tell me briefly what you're looking for. I can reply in Dutch, English, Kurdish, Turkish or Arabic.",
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
        f'              <li><a href="{home_link(lang, section, current) if section else href(lang, page_key)}">{label}</a></li>'
        for key, label, page_key, section in NAV[lang]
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
          <h2 class="footer-title" data-footer-title>{f["title"]}</h2>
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
  <meta name="theme-color" content="#15110e">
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
  <link rel="preload" href="{asset(lang, "fonts/newsreader-latin-standard-normal.woff2")}" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{asset(lang, "fonts/schibsted-grotesk-latin-wght-normal.woff2")}" as="font" type="font/woff2" crossorigin>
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

# Languages: (code, flag file in assets/img/flags, name, how the language calls itself, "in <language>")
LANGS = {
    "nl": [("NL", "nl", "Nederlands", "Taal van deze site", "in het Nederlands"),
           ("EN", "en", "Engels", '<span lang="en">English</span>', "in het Engels"),
           ("KU", "ku", "Koerdisch", '<span lang="ku">Kurdî (Kurmancî)</span>', "in het Koerdisch"),
           ("TR", "tr", "Turks", '<span lang="tr">Türkçe</span>', "in het Turks"),
           ("AR", "ar", "Arabisch", '<span lang="ar" dir="rtl">العربية</span>', "in het Arabisch")],
    "en": [("NL", "nl", "Dutch", '<span lang="nl">Nederlands</span>', "in Dutch"),
           ("EN", "en", "English", "Language of this site", "in English"),
           ("KU", "ku", "Kurdish", '<span lang="ku">Kurdî (Kurmancî)</span>', "in Kurdish"),
           ("TR", "tr", "Turkish", '<span lang="tr">Türkçe</span>', "in Turkish"),
           ("AR", "ar", "Arabic", '<span lang="ar" dir="rtl">العربية</span>', "in Arabic")],
}


def service_index(lang):
    """The six services as (id on the services page, title, starting price)."""
    out = []
    for x in SERVICES[lang][:5]:
        out.append((x["id"], x["title"], PRICES[lang][x["value"]][0]))
    m = MAINT[lang]
    out.append((m["id"], m["h2"], f'{m["plans"][0]["price"]} {m["per"]}'))
    return out


ABOUT = {
    "nl": dict(
        h2="Over mij",
        lead=f"Hoi, ik ben {NAME}. Onder de naam {BRAND} help ik ondernemers met websites, code, planning, onderzoek en drukwerk.",
        blocks=[
            ("Beginner, en daar ben ik eerlijk over",
             ["Ik ben net begonnen als freelancer. Ik heb nog geen lange lijst met klanten, maar wel veel motivatie. Ik bouw graag dingen en houd mezelf graag bezig. En ik ben perfectionistisch: ik ben pas tevreden als alles klopt.",
              "Dat betekent dat ik niet de snelste ben. Wel krijg je iemand die extra goed oplet, alles twee keer controleert en eerlijk zegt wat wel en niet kan."]),
            ("PAY", []),
            ("Mijn verhaal",
             ["Nederlands is niet mijn eerste taal. Toen ik naar Nederland kwam, heb ik eerst de taal geleerd en ben ik daarna aan de gewone schoolroute begonnen. Op dit moment maak ik de middelbare school af en bouw ik ernaast aan Klopem.",
              "Daardoor weet ik hoe het is om ergens helemaal opnieuw te beginnen, en hoe belangrijk het is dat iemand dingen duidelijk uitlegt. Dat probeer ik voor mijn klanten ook te doen."]),
            ("Voor wie ik werk",
             ["Ik werk vooral voor starters en kleine ondernemers in Eindhoven en de rest van Noord-Brabant. Ook als je al wat langer meegaat en gewoon een betrouwbare, betaalbare website wilt zonder technisch gedoe, ben je bij mij aan het juiste adres."]),
            ("Buiten het werk",
             ["Ik ga graag naar de sportschool, leer talen en verdiep me in geschiedenis. Verder houd ik van kunst en muziek, en speel ik graag videogames."]),
        ],
        pay_h="Lage prijs, volle inzet",
        pay="Als beginnende ontwikkelaar houd ik mijn prijzen bewust laag. Dat betekent niet dat ik minder mijn best doe: je krijgt altijd mijn volle inzet. En bij een project betaal je pas bij de oplevering, als alles werkt zoals we hebben afgesproken.",
        skills_h="Waar ik mee werk",
        skills=[("HTML en CSS", "structuur en vormgeving"), ("JavaScript", "interactie"), ("Python", "automatisering"),
                ("Git en GitHub", "versiebeheer"), ("Responsive webdesign", "van telefoon tot computer"),
                ("Webbeveiliging", "HTTPS, spam en privacy"), ("Projectplanning", "Agile en Scrum"),
                ("Onderzoek en rapportage", "helder opgeschreven"), ("Ontwerp voor drukwerk", "posters en flyers")],
        close="Wil je me eerst persoonlijk leren kennen voordat we samenwerken? Dat snap ik helemaal. {link}, dan maken we kennis.",
        close_link="Stuur me een bericht",
        comment="<!-- AANPASSEN: deel je iets liever niet? Pas de tekst aan of haal een blok weg in tools/build.py (ABOUT). -->",
    ),
    "en": dict(
        h2="About me",
        lead=f"Hi, I'm {NAME}. Under the name {BRAND}, I help businesses with websites, code, planning, research and print design.",
        blocks=[
            ("A beginner, and honest about it",
             ["I've only just started as a freelancer. I don't have a long list of clients yet, but I do have plenty of motivation. I love building things and keeping myself busy. And I'm a perfectionist: I'm only happy when everything is right.",
              "That means I'm not the fastest. What you do get is someone who pays extra attention, checks everything twice and tells you honestly what is and isn't possible."]),
            ("PAY", []),
            ("My story",
             ["Dutch isn't my first language. When I came to the Netherlands, I first learned the language and then started the regular school curriculum. Right now I'm finishing secondary school and building Klopem alongside it.",
              "Because of that, I know what it's like to start over somewhere completely new, and how much it matters when someone explains things clearly. That's what I try to do for my clients too."]),
            ("Who I work for",
             ["I mainly work for start-ups and small business owners in Eindhoven and the rest of North Brabant. If you've been around a while and simply want a reliable, affordable website without the technical hassle, you're in the right place."]),
            ("Outside of work",
             ["I like going to the gym, learning languages and reading up on history. I also love art and music, and I enjoy playing video games."]),
        ],
        pay_h="Low price, full effort",
        pay="As a developer who's just starting out, I keep my prices low on purpose. That doesn't mean I try any less: you always get my full effort. And for a project, you only pay on delivery, once everything works the way we agreed.",
        skills_h="What I work with",
        skills=[("HTML and CSS", "structure and styling"), ("JavaScript", "interaction"), ("Python", "automation"),
                ("Git and GitHub", "version control"), ("Responsive web design", "from phone to computer"),
                ("Web security", "HTTPS, spam and privacy"), ("Project planning", "Agile and Scrum"),
                ("Research and reporting", "clearly written"), ("Print design", "posters and flyers")],
        close="Would you like to get to know me personally before we work together? I completely understand. {link} and we'll get acquainted.",
        close_link="Send me a message",
        comment="<!-- EDIT: rather not share something? Change the text or remove a block in tools/build.py (ABOUT). -->",
    ),
}

# ---------------------------------------------------------------- HOME

def home(lang):
    s = SERVICES[lang]
    m = MAINT[lang]
    ids = HOME_IDS[lang]
    if lang == "nl":
        t = dict(
            title=f"{BRAND} | {NAME}, ontwikkelaar in Noord-Brabant",
            desc="Veilige, betaalbare websites, code, projectmanagement, onderzoek en drukwerk voor ondernemers in Eindhoven en Noord-Brabant. Vraag vrijblijvend een offerte aan.",
            h1=["Niet de snelste.", "Wel de zorgvuldigste."],
            intro=f"Ik ben ontwikkelaar en projectmanager uit Noord-Brabant. Onder de naam {BRAND} bouw ik veilige, betaalbare websites en houd ik projecten overzichtelijk, van eerste idee tot lancering.",
            b1="Vraag een offerte aan", b2="Bekijk mijn diensten",
            s_h2="Waar ik je mee help",
            s_lead="Zes soorten klussen, één aanpak: eerlijk, zorgvuldig en zonder vakjargon.",
            s_list="Diensten",
            from_="Vanaf", more="Alles over deze dienst", quote="Vraag een offerte aan",
            maint_desc="Een website is nooit helemaal af. Ik houd hem veilig, up-to-date en online, met een pakket dat bij jou past.",
            maint_more="Bekijk de pakketten",
            other=f'Staat jouw klus er niet tussen? {text_link("Vraag het gewoon", href(lang, "contact"))}. Als ik het niet goed kan, zeg ik dat eerlijk.',
            l_h2="In jouw taal",
            l_lead="Uitleg in de taal waarin jij je het prettigst voelt. Zo zijn er geen misverstanden.",
            l_hint="Kies een taal om me direct in die taal een bericht te sturen.",
            l_send="Stuur een bericht",
            lang_param="taal", form_id="formulier",
            p_h2="Zo werken we samen",
            p_lead="Vijf duidelijke stappen. Je weet altijd waar we staan.",
            steps=[
                ("Kennismaken", "We bespreken wat je nodig hebt, wat je budget is en wanneer het klaar moet zijn."),
                ("Plannen", "Je krijgt een offerte en een realistische planning. Pas als jij akkoord geeft, begin ik."),
                ("Bouwen", "Ik ga aan de slag en laat tussendoor zien hoe het ervoor staat. Jouw feedback neem ik mee."),
                ("Lanceren", "Alles wordt grondig getest voordat het live gaat of naar de drukker gaat."),
                ("Nazorg", "Na de oplevering blijf ik bereikbaar voor vragen, kleine aanpassingen en onderhoud."),
            ],
            step_word="Stap",
        )
    else:
        t = dict(
            title=f"{BRAND} | {NAME}, developer in North Brabant",
            desc="Secure, affordable websites, code, project management, research and print design for businesses in Eindhoven and North Brabant. Request a free, no-obligation quote.",
            h1=["Not the fastest.", "The most careful."],
            intro=f"I'm a developer and project manager from North Brabant in the Netherlands. Under the name {BRAND}, I build secure, affordable websites and keep projects organised, from first idea to launch.",
            b1="Request a quote", b2="See my services",
            s_h2="What I can help with",
            s_lead="Six kinds of work, one approach: honest, careful and free of jargon.",
            s_list="Services",
            from_="From", more="All about this service", quote="Request a quote",
            maint_desc="A website is never completely finished. I keep it safe, up to date and online, with a plan that suits you.",
            maint_more="See the plans",
            other=f'Is your job not on the list? {text_link("Just ask", href(lang, "contact"))}. If it\'s not something I do well, I\'ll tell you honestly.',
            l_h2="In your language",
            l_lead="Explanations in the language you're most comfortable with, so nothing gets lost in translation.",
            l_hint="Choose a language to send me a message in it.",
            l_send="Send a message",
            lang_param="language", form_id="form",
            p_h2="How we'll work together",
            p_lead="Five clear steps. You always know where things stand.",
            steps=[
                ("Get acquainted", "We talk about what you need, your budget and when it needs to be ready."),
                ("Plan", "You get a quote and a realistic schedule. I only start once you agree."),
                ("Build", "I get to work and show you progress along the way. Your feedback is taken on board."),
                ("Launch", "Everything is tested thoroughly before it goes live or goes to the printer."),
                ("Aftercare", "After delivery, I stay available for questions, small changes and maintenance."),
            ],
            step_word="Step",
        )
    a = ABOUT[lang]
    contact = href(lang, "contact")
    svc_param = "dienst" if lang == "nl" else "service"

    # --- the six services: numbered list on the left, one open panel on the right
    tabs, panels = [], []
    for i, x in enumerate(s[:5] + [None], 1):
        num = f"{i:02d}"
        if x is None:  # number 06: maintenance
            sid, title = m["id"], m["h2"]
            plans = "\n".join(
                f'            <li><span>{pl["name"]}</span><span>{pl["price"]} {m["per"]}</span></li>' for pl in m["plans"])
            content = f"""          <p>{t["maint_desc"]}</p>
          <ul class="svc-plans">
{plans}
          </ul>
          <div class="svc-actions">
            {btn(t["quote"], f"{contact}?{svc_param}=maintenance")}
            {text_link(t["maint_more"], href(lang, "services", frag="#" + m["id"]))}
          </div>"""
        else:
            sid, title = x["id"], x["title"]
            amount, unit, _ = PRICES[lang][x["value"]]
            items = "\n".join(f"            <li>{it}</li>" for it in x["items"])
            content = f"""          <p>{x["desc"]}</p>
          <ul class="svc-items">
{items}
          </ul>
          <p class="svc-price">{t["from_"]} <strong>{amount}</strong> {unit}</p>
          <div class="svc-actions">
            {btn(t["quote"], f'{contact}?{svc_param}={x["value"]}')}
            {text_link(t["more"], href(lang, "services", frag="#" + sid))}
          </div>"""
        tabs.append(f'        <li><a class="svc-tab" href="#svc-{sid}" data-tab><span class="svc-num">{num}</span><span class="svc-name">{title}</span></a></li>')
        panels.append(f"""        <section class="svc-panel" id="svc-{sid}" aria-labelledby="svc-{sid}-title" data-panel>
          <p class="svc-panel-num" aria-hidden="true">{num}</p>
          <h3 id="svc-{sid}-title">{title}</h3>
{content}
        </section>""")
    tabs = "\n".join(tabs)
    panels = "\n".join(panels)
    drift = "".join(f"<li>{title}</li>" for _, title, _ in service_index(lang))

    # --- Over mij
    blocks = []
    for h, paras in a["blocks"]:
        if h == "PAY":
            blocks.append(f"""      <div class="pay-note">
        <h3>{a["pay_h"]}</h3>
        <p>{a["pay"]}</p>
      </div>""")
            continue
        ps = "\n".join(f"        <p>{p}</p>" for p in paras)
        blocks.append(f"""      <div class="about-block">
        <h3>{h}</h3>
{ps}
      </div>""")
    blocks = "\n".join(blocks)
    skills = "\n".join(f"          <li><strong>{n}</strong> <span>{d}</span></li>" for n, d in a["skills"])
    close = a["close"].format(link=text_link(a["close_link"], contact))

    # --- languages
    langs = "\n".join(
        f"""      <li>
        <a class="lang-card" href="{contact}?{t["lang_param"]}={flag}#{t["form_id"]}">
          <img class="flag" src="{asset(lang, "img/flags/" + flag + ".svg")}" width="44" height="33" alt="" loading="lazy">
          <span class="lang-code" aria-hidden="true">{code}</span>
          <span class="lang-name">{name}</span>
          <span class="lang-native">{native}</span>
          <span class="visually-hidden">: {t["l_send"]} {phrase}</span>
        </a>
      </li>""" for code, flag, name, native, phrase in LANGS[lang]
    )

    # --- process steps
    steps = "\n".join(
        f"""        <li class="step" data-step>
          <h3 class="step-head"><span class="step-num"><span class="visually-hidden">{t["step_word"]} </span>{n}</span> <span class="step-title">{h}</span></h3>
          <p>{p}</p>
        </li>""" for n, (h, p) in enumerate(t["steps"], 1)
    )

    body = f"""
<section class="hero" aria-labelledby="hero-title">
  <div class="container hero-grid">
    <div class="hero-text">
      <h1 class="hero-title" id="hero-title">{hero_lines(t["h1"])}</h1>
      <p class="hero-intro">{t["intro"]}</p>
      <div class="btn-row">
        {btn(t["b1"], contact)}
        {btn(t["b2"], "#" + ids["services"], "secondary")}
      </div>
    </div>
    <div class="hero-card" data-tilt>
{textwrap.indent(name_card(lang), "      ")}
    </div>
  </div>
</section>

<div class="drift" aria-hidden="true">
  <div class="drift-track">
    <ul>{drift}</ul>
    <ul>{drift}</ul>
  </div>
</div>

<section class="section" id="{ids["services"]}" aria-labelledby="services-title">
  <div class="container">
    <div class="section-intro">
      <h2 id="services-title">{t["s_h2"]}</h2>
      <p class="lead">{t["s_lead"]}</p>
    </div>
    <div class="svc" data-tabs>
      <ol class="svc-list" aria-label="{t["s_list"]}">
{tabs}
      </ol>
      <div class="svc-panels">
{panels}
      </div>
    </div>
    <p class="svc-other">{t["other"]}</p>
  </div>
</section>

<section class="section about" id="{ids["about"]}" aria-labelledby="about-title">
  <div class="container about-grid">
    <div class="about-intro">
      <h2 id="about-title">{a["h2"]}</h2>
      <p class="lead">{a["lead"]}</p>
    </div>
    <div class="about-body">
      {a["comment"]}
{blocks}
      <div class="about-skills">
        <h3>{a["skills_h"]}</h3>
        <ul class="skills">
{skills}
        </ul>
      </div>
      <p class="about-close">{close}</p>
    </div>
  </div>
</section>

<section class="section" id="{ids["langs"]}" aria-labelledby="langs-title">
  <div class="container">
    <div class="section-intro">
      <h2 id="langs-title">{t["l_h2"]}</h2>
      <p class="lead">{t["l_lead"]}</p>
    </div>
    <ul class="langs">
{langs}
    </ul>
    <p class="langs-hint">{t["l_hint"]}</p>
  </div>
</section>

<section class="section" id="{ids["process"]}" aria-labelledby="process-title">
  <div class="container">
    <div class="section-intro">
      <h2 id="process-title">{t["p_h2"]}</h2>
      <p class="lead">{t["p_lead"]}</p>
    </div>
    <div class="stepper" data-stepper>
      <ol class="steps">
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
        ("Wat kost het?", "Bij elke dienst staat een vanafprijs; een website heb je al vanaf €250. Wat het precies kost, hangt af van wat je nodig hebt. Je krijgt altijd eerst een offerte op maat, zodat je vooraf weet waar je aan toe bent. Bij een project betaal je pas bij de oplevering, als alles werkt zoals we hebben afgesproken."),
        ("Hoe lang duurt een project?", "Ik werk zorgvuldig en ik ben ook student, dus ik plan liever ruim dan te krap. Bij de offerte krijg je een realistische planning."),
        ("Ik weet niets van techniek. Is dat een probleem?", "Helemaal niet. Ik leg alles uit in gewone taal. Jij hoeft alleen te vertellen wat je wilt bereiken."),
        ("Hoe zorg je voor een veilige website?", "Veiligheid neem ik vanaf het begin mee: een beveiligde verbinding (HTTPS), niet meer persoonsgegevens verzamelen dan nodig, bescherming tegen spam en regelmatig onderhoud."),
        ("In welke talen kan ik contact opnemen?", "In het Nederlands, Engels, Koerdisch (Kurmancî) of Turks. Arabisch spreek en lees ik ook; mijn Modern Standaard Arabisch (fusha) is beter dan mijn spreektaal."),
        ("Je zit vol. Kan ik toch boeken?", "Ja. Stuur gewoon een aanvraag, dan kom je op de wachtlijst. Op de contactpagina en onderaan elke pagina zie je hoeveel plek er is en wanneer ik naar verwachting weer kan starten."),
    ],
    "en": [
        ("What does it cost?", "Each service shows a starting price; websites start at €250. The exact cost depends on what you need. You always get a tailored quote first, so you know where you stand before anything starts. For a project, you only pay on delivery, once everything works the way we agreed."),
        ("How long does a project take?", "I work carefully and I'm also a student, so I'd rather plan generously than too tightly. You get a realistic schedule together with the quote."),
        ("I don't know anything about technology. Is that a problem?", "Not at all. I explain everything in plain language. All you need to tell me is what you want to achieve."),
        ("How do you keep a website secure?", "I build security in from the start: a secure connection (HTTPS), collecting no more personal data than needed, spam protection and regular maintenance."),
        ("Which languages can I contact you in?", "Dutch, English, Kurdish (Kurmanji) or Turkish. I also speak and read Arabic; my Modern Standard Arabic (fusha) is better than my spoken dialect."),
        ("You're fully booked. Can I still book?", "Yes. Just send a request and you'll go on the waiting list. The contact page and the bottom of every page show how much room there is and when I expect to be able to start again."),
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
        plan_btn = btn(f'{m["choose"]} {pl["name"]}', plan_url, "primary" if pl["featured"] else "secondary")
        plans.append(f"""      <li class="plan{" plan-featured" if pl["featured"] else ""}">{badge}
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
    return f"""<section class="section section-band" id="{m["id"]}" aria-labelledby="{m["id"]}-title">
  <div class="container">
    <div class="section-head">
      <h2 id="{m["id"]}-title">{m["h2"]}</h2>
      <p class="lead">{m["lead"]}</p>
    </div>
    {m["plan_comment"]}
    <ul class="plans">
{plans}
    </ul>

    <div class="maint-explain">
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

    <div class="glossary">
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
        cls = "service service-other" if other else "service"
        cta = btn(x["cta"], f'{href(lang, "contact")}?{param}={x["value"]}', "secondary" if other else "primary")
        blocks.append(f"""  <article class="{cls}" id="{x["id"]}" aria-labelledby="{x["id"]}-title">
    <div>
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
      <h2 id="faq-title">{t["faq_h2"]}</h2>
    </div>
    <div class="faq">
{faq}
    </div>
  </div>
</section>

"""
    return page(lang, "services", t["title"], t["desc"], indent(body))


# ---------------------------------------------------------------- CONTACT

def contact(lang):
    s = SERVICES[lang]
    if lang == "nl":
        t = dict(
            title=f"Contact | {BRAND}",
            desc="Neem contact op met Klopem voor een offerte. Mail of vul het formulier in; je krijgt binnen een dag antwoord.",
            h1="Laten we het over je project hebben.",
            lead="Vul het formulier in of stuur een e-mail. Vertel wat je nodig hebt, dan denk ik met je mee.",
            email_h="E-mail", copy="Kopieer e-mailadres",
            facts_h="Goed om te weten",
            facts=[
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
            submit="Verstuur bericht", form_id="formulier",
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
            lead="Fill in the form or send an email. Tell me what you need and I'll think along with you.",
            email_h="Email", copy="Copy email address",
            facts_h="Good to know",
            facts=[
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
            submit="Send message", form_id="form",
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
        f'            <option value="{v}" data-code="{code}"{rtl if v == "العربية" else ""}>{l}</option>'
        for (v, l), code in zip(langs, ["nl", "en", "ku", "tr", "ar"])
    )
    body = f"""
{page_head(t["h1"], t["lead"])}

<section class="section flush-top" aria-label="{t["form_h"]}">
  <div class="container contact-grid">
    <div class="contact-aside">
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

    <div class="contact-form-wrap" id="{t["form_id"]}">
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
          <button class="btn btn-primary" type="submit"><span data-submit-label>{t["submit"]}</span></button>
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
  <div class="container legal">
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
    :root { --bg:#15110e; --ink:#f2ebdf; --soft:#b8ad9e; --line:#3a3129; --wine:#7a1d2c; --wine-hover:#8f2536; --strong:#8a7f72; }
    * { box-sizing: border-box; }
    body { margin:0; min-height:100vh; display:grid; place-items:center; padding:2rem 1.25rem;
      background:var(--bg); color:var(--ink); font-size:1.125rem; line-height:1.65;
      font-family:-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif; }
    main { width:100%; max-width:40rem; }
    .code { display:block; font-family:Georgia, "Times New Roman", serif; font-size:clamp(5rem, 3rem + 10vw, 8.5rem);
      line-height:1; letter-spacing:-.04em; color:var(--soft); }
    h1 { margin:1.5rem 0 0; font-family:Georgia, "Times New Roman", serif; font-weight:400;
      font-size:clamp(2rem, 1.4rem + 2.4vw, 3rem); line-height:1.1; letter-spacing:-.02em; }
    p { margin:1rem 0 0; color:var(--soft); }
    .en { margin-top:2.25rem; padding-top:1.75rem; border-top:1px solid var(--line); }
    .en h2 { margin:0; font-family:Georgia, "Times New Roman", serif; font-weight:400; font-size:1.5rem; color:var(--ink); }
    .btns { display:flex; flex-wrap:wrap; gap:.75rem; margin-top:2.25rem; }
    a.btn { display:inline-flex; align-items:center; min-height:50px; padding:.8rem 1.6rem; border-radius:999px;
      font-weight:500; text-decoration:none; background:var(--wine); color:var(--ink); transition:background-color .25s ease; }
    a.btn:hover { background:var(--wine-hover); }
    a.btn.alt { background:transparent; border:1px solid var(--strong); }
    a.btn.alt:hover { border-color:var(--ink); }
    a:focus-visible { outline:2px solid var(--ink); outline-offset:3px; }
    @media (prefers-reduced-motion: no-preference) {
      main > * { animation:rise .9s cubic-bezier(.2,.7,.1,1) both; }
      main > :nth-child(2) { animation-delay:.06s; } main > :nth-child(3) { animation-delay:.12s; }
      main > :nth-child(4) { animation-delay:.18s; } main > :nth-child(5) { animation-delay:.24s; }
      @keyframes rise { from { opacity:0; transform:translateY(16px); } }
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
  <meta name="theme-color" content="#15110e">
  <style>{STYLE_404}</style>
</head>
<body>
  <main>
    <span class="code" aria-hidden="true">404</span>
    <h1>Deze pagina bestaat niet (meer).</h1>
    <p>Misschien is de link verouderd of zit er een typfout in het adres. Geen zorgen: via de homepage vind je alles terug.</p>
    <div class="en" lang="en">
      <h2>This page doesn't exist (anymore).</h2>
      <p>The link may be outdated, or there may be a typo in the address. Head to the home page to find your way.</p>
    </div>
    <div class="btns">
      <a class="btn" href="/" data-home>Naar de homepage</a>
      <a class="btn alt" href="/en/index.html" data-home="en/index.html" lang="en">Go to the home page</a>
    </div>
  </main>
  <script>{SCRIPT_404}</script>
</body>
</html>
"""


# ---------------------------------------------------------------- write

def redirect_page(path, lang, page_key, frag):
    """A tiny page at an old address that sends visitors on to the new place."""
    here_en = path.startswith("en/")
    target = href("en" if here_en else "nl", page_key, to_lang=lang, frag=frag)
    text = ("Deze pagina is verplaatst naar" if lang == "nl" else "This page has moved to")
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <!-- Old address: sends visitors on to the new place. Generated by tools/build.py. -->
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; base-uri 'none'; form-action 'none'">
  <meta http-equiv="refresh" content="0; url={target}">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <meta name="color-scheme" content="dark">
  <link rel="canonical" href="{SITE_URL}{PAGES[page_key][lang]}{frag}">
  <title>{BRAND}</title>
</head>
<body>
  <p>{text} <a href="{target}">{target}</a>.</p>
</body>
</html>
"""


BUILDERS = {"home": home, "services": services, "contact": contact, "privacy": privacy}

for key, fn in BUILDERS.items():
    for lang in ("nl", "en"):
        path = os.path.join(OUT, PAGES[key][lang])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fn(lang))
        print("wrote", PAGES[key][lang])

for old_path, (lang, page_key, frag) in REDIRECTS.items():
    with open(os.path.join(OUT, old_path), "w", encoding="utf-8") as f:
        f.write(redirect_page(old_path, lang, page_key, frag))
    print("wrote", old_path, "(sends on to", PAGES[page_key][lang] + frag + ")")

with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
    f.write(not_found())
print("wrote 404.html")
