# Klopem — website of Mohamad Nour Hammadeh

A static portfolio and services website in Dutch (main language) and English, ready for GitHub Pages.
Plain HTML, CSS and JavaScript, with no frameworks or outside libraries. The pages are made by
one small Python script (`tools/build.py`, see section 4), but the finished pages are already in
this repository, so GitHub Pages needs nothing to install.

---

## 1. Publish the site on GitHub Pages

1. Make sure this code is on your **`main`** branch. If it is on another branch (for example a
   `claude/...` branch), open a pull request on GitHub and merge it into `main`.
2. On github.com, open the repository and go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Choose branch **`main`** and folder **`/ (root)`**, then click **Save**.
5. Wait one or two minutes. Your site will be live at:
   **https://klopem.github.io/All-Bout-Me/**

> GitHub Pages is free for **public** repositories. A private repository needs a paid GitHub plan.

After this, every change you commit to `main` goes live automatically within a minute or two.

---

## 2. Make the contact form work (one-time, free)

GitHub Pages can only serve files. It cannot receive form messages. That's why the form sends
messages through **Web3Forms**, a free service that forwards each message to your email.
No account or password is needed.

> **Already done:** your key is in the site and the form works. The steps below are for when you
> want a new key: change `ACCESS_KEY` in `tools/build.py` and run it, or edit both contact pages
> as in steps 4–6.

1. Go to **https://web3forms.com**.
2. Under "Create your Access Key", enter **klopemserok@gmail.com** and submit.
3. Check your inbox. Web3Forms emails you an **access key**: a long code like
   `a1b2c3d4-....`.
4. In this repository, open **`contact.html`** and click the pencil icon to edit it.
5. Find this line and replace `YOUR_ACCESS_KEY_HERE` with your key:
   ```html
   <input type="hidden" name="access_key" value="YOUR_ACCESS_KEY_HERE">
   ```
6. Commit the change. Then do **exactly the same in `en/contact.html`**.
7. Test it: fill in the form on your live site and check your inbox (and spam folder).

**Good to know**
- The access key is **meant to be public**. It can only send messages to your inbox, so it's safe
  to have in your HTML.
- The free plan allows about 250 messages a month (check web3forms.com for current limits).
- **Before you add the key**, the form doesn't break. It tells visitors it isn't connected yet and
  offers to open their own email app with their message already filled in. Your email address is
  also shown on the contact page and in the footer of every page.

<details>
<summary>Prefer Formspree instead?</summary>

1. Create a free account at https://formspree.io and make a new form. You'll get an address like
   `https://formspree.io/f/abcdwxyz`. Its free plan has a lower monthly limit than Web3Forms.
2. In both `contact.html` and `en/contact.html`, change the form's `action="..."` to that address.
3. Delete the line with `name="access_key"`.

The rest of the form works the same way.
</details>

---

## 3. Update your "0/10 clients" availability counter

Everything is in one small file: **`assets/js/availability.js`**.

```js
window.KLOPEM_AVAILABILITY = {
  activeClients: 0,        // clients you're working with right now
  maxClients: 10,          // the most you take on at once
  nextOpening: null,       // when full: "2027-02-01" (the date you expect room again)
  lastUpdated: "2026-12-20",
};
```

Edit it on github.com with the pencil icon, then commit. The counter on the contact page and in
the footer of every page updates in both languages:

| Situation | What visitors see |
|---|---|
| Plenty of room | "Beschikbaar / Available" with a red dot |
| 3 or fewer spots left | "Bijna vol / Almost full" with a red dot |
| All spots taken | "Vol / Full" with an empty ring, the date from `nextOpening`, and a waiting-list note on the contact form |

Each form message also includes the availability at the moment it was sent (e.g. `0/10 (open)`).

> **Is this a "login system"?** Kind of. Your GitHub login is the login: only you can edit the
> file. A separate login page with a dashboard would need a server, which GitHub Pages doesn't
> have. This file-based approach is free and can't break.

---

## 4. Things to customise

Search the files for these markers. They are comments, so visitors never see them:

| Marker | Meaning |
|---|---|
| `AANPASSEN` / `EDIT` | Text you should check or fill in |
| `VOORBEELDPRIJS` / `EXAMPLE PRICE` | A starting price that is still an example |
| `FORMULIER INSTELLEN` / `FORM SETUP` | Contact form key (see section 2) |

Each Dutch page has an English twin in the `en/` folder. **Change both** when you edit text.

> **Important: the pages are generated.** All 8 pages, `404.html` and the 4 forwarding pages are written by
> `tools/build.py` (see "Editing with the page generator" below). A quick fix directly in an
> HTML file works, but the next time the generator runs it overwrites that file. So make the
> same change in `tools/build.py` too (or ask whoever runs it to).

| What | Where |
|---|---|
| Email address | Appears on every page. Change `EMAIL` in `tools/build.py` and run it (or "find and replace" `klopemserok@gmail.com` in all `.html` files) |
| Starting prices per service | `diensten.html` and `en/services.html`: the number in `<strong>€250</strong>` next to "Vanaf" / "From". Yours: website from €250 (one page), €400–€750 for 3–5 pages (the line under it), and €20 an hour for project management. Software (€50), research (€60) and print (€40) are still **example prices**, marked `VOORBEELDPRIJS` / `EXAMPLE PRICE` |
| Maintenance plans (Basis, Standaard, Compleet) | Same pages, section "Onderhoud en beveiliging" / "Maintenance and security": €10, €25 and €60 a month, plus €20 an hour for extra work. What each plan includes can be changed too. Basis includes the hosting and domain costs, so check that a client's domain fits in that price |
| "Vanaf €250" on the home page and in the FAQ | `index.html`, `diensten.html` and their English versions: search for `€250` if you change the website price |
| Services and their bullet points | `diensten.html` and `en/services.html`; short versions on `index.html` and `en/index.html` |
| Your story and skills | `ABOUT` in `tools/build.py` (the skills list is in there too). It shows on the home page, in the "Over mij" / "About me" section. The note "Lage prijs, volle inzet" (low price, full effort, you pay on delivery) is there too |
| The five languages on the home page | `LANGS` in `tools/build.py`. The flags are in `assets/img/flags/`. Clicking a language opens the contact form with that language already chosen |
| What the menu previews show (computers only) | `PREVIEW` in `tools/build.py` |
| Privacy notice | `privacy.html` and `en/privacy.html`. A simple starting point, not legal advice. Check how long you keep messages |
| KvK number | Once you register with the Dutch Chamber of Commerce (KvK), Dutch rules require your KvK number on your website. Put it in `assets/js/footer-config.js` (see "Footer settings" below) |
| Colours and sizes | The variables at the top of `assets/css/style.css` (see "Colours, fonts and motion" below) |
| Footer | `assets/js/footer-config.js` (see "Footer settings" below) |

### Pages that were removed

The separate **Werk** (portfolio) and **Over mij** (about) pages are gone: the services live on
the Diensten page, and your story is on the home page. Their old addresses still work and forward
visitors: `werk.html` goes to Diensten, `over-mij.html` to the "Over mij" part of the home page
(the same for `en/work.html` and `en/about.html`). When you have finished real client projects,
they can get a section on the home page.

### Footer settings

Everything in the footer is switched on or off in one small file:
**`assets/js/footer-config.js`**. Edit it on github.com with the pencil icon and commit; every
page follows within a minute or two.

| Setting | What it does |
|---|---|
| `contactBlock` | The big "Laten we samenwerken" block with your email and buttons |
| `contactBlockOnContactPage` | Also show that block and the counter on the contact page (off, because that page already shows both) |
| `availability` | Your 0/10 counter (the numbers still come from `availability.js`) |
| `links` | Page links, GitHub and the language switch |
| `legal` | A bottom line with ©, your name and the privacy link. Off for now |
| `kvkNumber` | Your 8-digit KvK number, e.g. `"12345678"`. It shows in the bottom line, so also set `legal: true` |
| `layout` | `"wide"` (blocks side by side) or `"centered"` |
| `texts` | Your own title, text and button label for the contact block, per language. Put `*stars*` around words to give them the accent colour |
| `extraLinks` | Extra links under "Contact", e.g. LinkedIn. Only `https://`, `mailto:` and `tel:` links are accepted |

Without JavaScript, visitors see the standard footer.

### Colours, fonts and motion

The site uses **three colours**, set at the top of `assets/css/style.css`:

| Variable | Colour | Used for |
|---|---|---|
| `--night` | `#15110e` | Background (a warm black) |
| `--ivory` | `#f2ebdf` | Text and the name card |
| `--wine` | `#7a1d2c` | Used sparingly: buttons, the MNH mark, the current step |

Everything else (raised surfaces, hairlines, softer text, a light rose for small accent text) is a
shade of these three, listed right under them. Change a colour there and the whole site follows.

**Fonts:** headings use **Newsreader** (a serif), text uses **Schibsted Grotesk**. Both are stored
in `assets/fonts/`, so no outside font service is used. Both are free under the SIL Open Font
License (`OFL-Newsreader.txt`, `OFL-SchibstedGrotesk.txt`).

**Flags:** the Dutch, British, Turkish and Arab League flags in `assets/img/flags/` come from
flag-icons (MIT license, see `LICENSE.txt` there). The Kurdistan flag was drawn for this site.

**Motion** is plain CSS and a little JavaScript in `main.js`, no libraries:

- When the home page opens, the headline rises line by line and the name card settles in.
- Under it, the list of services drifts slowly to the left. It pauses when you hover it.
- Clicking a service (01 to 06) slides its details in. The arrow keys also move between services.
- In "Zo werken we samen", the line fills up to the step you click (or hover with a mouse). On
  phones it follows you as you scroll past the steps.
- On a computer, hovering the menu opens a preview under the bar. Moving to the next item slides
  its preview in from that side.
- The name card tilts a little towards the mouse.
- Moving between pages fades in browsers that support it.

**Visitors who ask their device for less motion** get a still page: the list doesn't drift and
nothing slides, the service details just swap with a short fade. Without JavaScript, every service
shows one under the other and the steps show as a plain list.

### Editing with the page generator

All pages are written by **`tools/build.py`**: the texts, prices, services and plans are in that
one file, in Dutch and English side by side. After a change, run from the repository folder:

```bash
python3 tools/build.py
```

It rewrites the 8 pages, `404.html` and the 4 forwarding pages, and also works out the security fingerprints (see
section 8) so you never have to. It needs only Python 3, nothing else. Check the result with
the local preview (section 7), then commit the changed files.

---

## 5. Optional: visitor statistics

The site has **no cookies and no trackers**. If you'd like to see visitor numbers, free,
privacy-friendly options include **Cloudflare Web Analytics** and **GoatCounter** (check their
current terms for business use). Each gives you one `<script>` line to paste before `</head>` on
every page. If you add one, update the "Cookies" part of the privacy notice, **and** add the
service's address to the security rule on every page (see section 8), or the browser will block it.

---

## 6. Renaming the repository or using your own domain

All links between pages are relative, so the site keeps working if you rename the repository
(the address becomes `https://klopem.github.io/NEW-NAME/`). If you rename it to
`klopem.github.io`, the site moves to `https://klopem.github.io/`.

For your own domain (e.g. `klopem.nl`), see **Settings → Pages → Custom domain** and GitHub's guide
"Managing a custom domain for your GitHub Pages site".

One thing does not follow a rename: the preview picture shown when someone shares your link
(WhatsApp, LinkedIn and so on). Every page names it with the full address
`https://klopem.github.io/All-Bout-Me/assets/img/og-image.png` in an `og:image` line near the
top. After a rename or a new domain, search all pages for `og-image.png` and change that address.

---

## 7. Preview on your own computer

Open `index.html` in your browser by double-clicking it. Everything works except sending the
form. For a closer match to the live site, run a tiny local server in this folder:

```bash
python3 -m http.server 8000
```

Then visit http://localhost:8000.

---

## 8. Security

There is no server, database or login behind this site, so there is nothing to break into on
your side: GitHub hosts the files and Web3Forms handles the form. What the site does to protect
your visitors and your inbox:

- **A strict security rule on every page** (the `Content-Security-Policy` line near the top of
  each HTML file). The browser only runs scripts, styles, fonts and images from this site, and
  only sends form messages to Web3Forms. If someone ever slipped a script into a page, the
  browser would refuse to run it.
  - If you add an outside service (analytics, an embedded map, a font from Google), add its
    address to that line on **every** page, or the browser will block it. Example for
    GoatCounter: add `https://gc.zgo.at` to `script-src` and `https://YOURNAME.goatcounter.com`
    to both `connect-src` and `img-src`.
  - The line allows one small inline script in each page head by its fingerprint (`sha256-…`).
    It marks the page as "JavaScript on" before anything is drawn, so the phone menu folds away
    without a flash. Don't edit it in the HTML: change `INLINE_JS` in `tools/build.py` and run it,
    which updates the fingerprint on every page. (If they ever stop matching, the site still
    works; the phone menu then shows as a row of links.)
  - `404.html` has its own, even stricter rule with fingerprints of its `<style>` and `<script>`.
    They are also worked out by `tools/build.py`: edit `STYLE_404` and `SCRIPT_404` there and
    run it.
- **Spam protection on the form:** a hidden "botcheck" box that people never see but bots tick
  (Web3Forms then drops the message), and length limits on every field.
- **Your Web3Forms access key is public on purpose.** It can only send messages *to* you; it
  can't read your mail or change settings. If spam ever gets through, log in at web3forms.com
  and look at its spam settings first. A "prove you're human" box (Web3Forms supports hCaptcha)
  needs a small code change on both contact pages and new addresses in the security rule. You
  can also create a new key and replace the old one in both contact pages.
- **No cookies, no trackers, no outside fonts.** Visitors' browsers only talk to GitHub and, when
  they send the form, Web3Forms.

**Do this once in GitHub:** go to **Settings → Pages** and tick **Enforce HTTPS** (it may take a
few minutes to become clickable after Pages is switched on). Everyone then gets the secure
`https://` version of the site.

---

## File overview

```
index.html            Home (Dutch)          en/index.html      Home (English)
diensten.html         Services              en/services.html
contact.html          Contact + form        en/contact.html
privacy.html          Privacy notice        en/privacy.html
404.html              "Page not found" (both languages)
werk.html, over-mij.html   Forward old links  en/work.html, en/about.html
tools/build.py        Page generator: all texts and prices; run it to rebuild the pages
assets/css/style.css  All styling (the three colours and sizes at the top)
assets/js/availability.js   ← your 0/10 counter
assets/js/footer-config.js  ← what the footer shows
assets/js/main.js     Menu and previews, counter, service panels, steps, footer settings, contact form
assets/fonts/         Newsreader and Schibsted Grotesk (SIL Open Font License)
assets/img/           Favicon, app icon, share picture; put your images here
assets/img/flags/     The five language flags
.nojekyll             Tells GitHub Pages to serve the files as-is
```

**Accessibility built in:** semantic HTML, a skip link, keyboard-friendly menu and form, visible
focus outlines, services and steps that work with the keyboard, large readable high-contrast
text, a headline that screen readers read as one sentence (the line-by-line animation is hidden
from them), and no motion for visitors who ask for less.
