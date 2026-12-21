# Klopem — website of Mohamad Nour Hammadeh

A static portfolio and services website in Dutch (main language) and English, ready for GitHub Pages.
Plain HTML, CSS and JavaScript: no build step, nothing to install.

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

Edit it on github.com with the pencil icon, then commit. The board on the home page and the
contact page updates in both languages:

| Situation | What visitors see |
|---|---|
| Plenty of room | Green "Beschikbaar / Available" |
| 3 or fewer spots left | Amber "Bijna vol / Almost full" |
| All spots taken | Red "Vol / Full", the date from `nextOpening`, and a waiting-list note on the contact form |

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
| `VOORBEELD` / `SAMPLE` | Example portfolio projects to replace or delete |
| `FORMULIER INSTELLEN` / `FORM SETUP` | Contact form key (see section 2) |

Each Dutch page has an English twin in the `en/` folder. **Change both** when you edit text.

| What | Where |
|---|---|
| Email address | Appears on every page. Use "find and replace" for `klopemserok@gmail.com` in all `.html` files |
| Starting prices per service | `diensten.html` and `en/services.html`: the number in `<strong>€250</strong>` next to "Vanaf" / "From". Yours: website from €250 (one page), €400–€750 for 3–5 pages (the line under it), and €20 an hour for project management. Software (€50), research (€60) and print (€40) are still **example prices**, marked `VOORBEELDPRIJS` / `EXAMPLE PRICE` |
| Maintenance plans (Basis, Standaard, Compleet) | Same pages, section "Onderhoud en beveiliging" / "Maintenance and security": €10, €25 and €60 a month, plus €20 an hour for extra work. What each plan includes can be changed too. Basis includes the hosting and domain costs, so check that a client's domain fits in that price |
| "Vanaf €250" on the home page and in the FAQ | `index.html`, `diensten.html` and their English versions: search for `€250` if you change the website price |
| Services and their bullet points | `diensten.html` and `en/services.html`; short versions on `index.html` and `en/index.html` |
| Your story, skills, education | `over-mij.html` and `en/about.html` |
| Portfolio | `werk.html` and `en/work.html` (see below) |
| Privacy notice | `privacy.html` and `en/privacy.html`. A simple starting point, not legal advice. Check how long you keep messages |
| KvK number | Once you register with the Dutch Chamber of Commerce (KvK), Dutch rules require your KvK number on your website. There is a marked spot in the footer of every page |
| Colours and sizes | The variables at the top of `assets/css/style.css` (e.g. `--accent: #c8102e;`) |

### Add a real project to your portfolio

In `werk.html` (and `en/work.html`), replace a sample `<li class="project" ...>` block with:

```html
<li class="project" data-category="web">
  <img class="project-img" src="assets/img/my-project.jpg" alt="Homepage of the bakery website">
  <div class="project-body">
    <div class="project-tags"><span class="tag">Website</span></div>
    <h2>Website for Bakkerij Example</h2>
    <p>What the client needed, what you did, and the result.</p>
    <dl class="project-meta">
      <dt>Rol</dt><dd>Design and build</dd>
      <dt>Middelen</dt><dd>HTML, CSS</dd>
    </dl>
    <a class="text-link" href="https://example.com">Bekijk de website</a>
  </div>
</li>
```

- `data-category` decides which filter button shows the project. Use one or more of `web`,
  `software`, `pm`, `research`, `design`, separated by spaces.
- Put images in `assets/img/`. On English pages the path starts with `../assets/img/`.
- For a client under a non-disclosure agreement, leave out the name and add
  `<span class="tag">Vertrouwelijke klant</span>` (English: `Confidential client`).
- When all samples are gone, delete the pink "Dit zijn voorbeelden" notice at the top of the page.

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
  - The line allows one small inline script by its fingerprint (`sha256-…`). Don't change
    `document.documentElement.classList.add("js");` in the page heads, or the fingerprint stops
    matching.
  - `404.html` has its own, even stricter rule with fingerprints of its `<style>` and `<script>`.
    If you edit either of them, the page loses its styling or script until the fingerprints are
    updated. Easiest: ask whoever edits it to recalculate them, or remove that one line.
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
werk.html             Portfolio             en/work.html
over-mij.html         About                 en/about.html
contact.html          Contact + form        en/contact.html
privacy.html          Privacy notice        en/privacy.html
404.html              "Page not found" (both languages)
assets/css/style.css  All styling (colours and sizes at the top)
assets/js/availability.js   ← your 0/10 counter
assets/js/main.js     Menu, counter, portfolio filter, contact form
assets/fonts/         Inter font (SIL Open Font License, see OFL-LICENSE.txt)
assets/img/           Favicon, app icon, share picture; put your images here
.nojekyll             Tells GitHub Pages to serve the files as-is
```

**Accessibility built in:** semantic HTML, a skip link, keyboard-friendly menu and form, visible
focus outlines, large readable text, light and dark mode that follow the visitor's device, and
reduced motion for visitors who ask for it.
