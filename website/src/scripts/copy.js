/*
 * Copy-to-clipboard for code blocks.
 * Button labels come from data attributes (localized by the template),
 * so this file contains no localized text.
 */
function setupCopyButtons() {
  document.querySelectorAll("button[data-copy-target]").forEach((button) => {
    button.addEventListener("click", async () => {
      const target = document.getElementById(button.dataset.copyTarget);
      if (!target) return;
      try {
        await navigator.clipboard.writeText(target.textContent ?? "");
        const idle = button.dataset.labelIdle ?? "";
        button.textContent = button.dataset.labelDone ?? idle;
        setTimeout(() => {
          button.textContent = idle;
        }, 1500);
      } catch {
        // Clipboard unavailable (permissions, non-secure context...):
        // the button does nothing. Very enterprise.
      }
    });
  });
}

setupCopyButtons();
