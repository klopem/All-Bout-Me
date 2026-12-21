/* ==========================================================================
   FOOTER SETTINGS  (instellingen voor de voettekst onderaan elke pagina)
   --------------------------------------------------------------------------
   Change a value below, save ("Commit changes" on GitHub) and every page
   follows within a minute or two.

     true  = show        false = hide
     Text between "quotes" can be changed freely.
     Leave a text empty ("") to keep the standard text.
     Put *stars* around words in a title to make them red.
   ========================================================================== */

window.KLOPEM_FOOTER = {
  // The big "Let's work together" block with your email address and buttons.
  contactBlock: true,

  // Also show the contact block and the client counter on the contact page?
  // (That page already shows both, so they are off there by default.)
  contactBlockOnContactPage: false,

  // Your client counter, like 0/10 (the numbers come from availability.js).
  availability: true,

  // Page links, GitHub and the language switch.
  links: true,

  // A bottom line with the year, your business name and the privacy link.
  legal: false,

  // Registered with the KvK? Put your 8-digit number here, e.g. "12345678".
  // It shows in the bottom line (so also set legal to true).
  kvkNumber: "",

  // "wide": blocks side by side.  "centered": everything centred.
  layout: "wide",

  // Your own texts for the contact block. Empty = standard text.
  texts: {
    nl: { title: "", text: "", button: "" },
    en: { title: "", text: "", button: "" },
  },

  // Extra links under "Contact". Only https://, mailto: and tel: links work.
  // Example:  { label: "LinkedIn", url: "https://www.linkedin.com/in/your-name" },
  extraLinks: [],
};
