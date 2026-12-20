/* ==========================================================================
   BESCHIKBAARHEID / AVAILABILITY  —  edit this file to update your counter
   --------------------------------------------------------------------------
   This is the only file you need to change when you take on or finish a
   client. The "0/10" board on the home page and the contact page updates
   automatically, in both Dutch and English.

   How to edit (no software needed):
     1. Open this file on github.com (assets/js/availability.js).
     2. Click the pencil icon ("Edit this file").
     3. Change the numbers below, then click "Commit changes".
     4. Your site updates within a minute or two.

   Rules: keep the quotes around dates, and keep the commas at the end of
   each line. Dates are written as "YYYY-MM-DD", e.g. "2027-02-01".
   ========================================================================== */

window.KLOPEM_AVAILABILITY = {
  // How many clients you are working with right now.
  activeClients: 0,

  // The most clients you take on at the same time.
  maxClients: 10,

  // Only used when you are full: the date you expect to have room again.
  // Use null (without quotes) if you don't know yet.
  nextOpening: null,

  // The date you last changed this file. Shown as "Last updated ...".
  lastUpdated: "2026-12-20",
};
