/*
 * Scroll position preservation across locale switches.
 * Clicking the header language pill saves the current offset in
 * sessionStorage; the target locale page restores it once on load.
 * This file contains no localized text.
 */
(function () {
  "use strict";

  const STORAGE_KEY = "lightsout:locale-scroll";

  const langLink = document.querySelector("a.lang");
  if (langLink) {
    langLink.addEventListener("click", () => {
      try {
        sessionStorage.setItem(STORAGE_KEY, String(window.scrollY));
      } catch {
        // Storage unavailable (e.g. strict private mode): offset is lost.
      }
    });
  }

  let saved = null;
  try {
    saved = sessionStorage.getItem(STORAGE_KEY);
    sessionStorage.removeItem(STORAGE_KEY);
  } catch {
    saved = null;
  }
  if (saved === null) {
    return;
  }

  const y = Number(saved);
  const restore = () => {
    // Override the CSS smooth scrolling so the jump is instant.
    const root = document.documentElement;
    const previous = root.style.scrollBehavior;
    root.style.scrollBehavior = "auto";
    window.scrollTo(0, y);
    root.style.scrollBehavior = previous;
  };
  restore();
  // Restore again once late layout shifts (widget, fonts) have settled.
  window.addEventListener("load", restore);
})();
