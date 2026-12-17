(() => {
  const preference = window.matchMedia("(prefers-color-scheme: dark)");
  const key = "sensory-dynamics-theme";
  let saved;
  try {
    saved = localStorage.getItem(key);
  } catch {
    saved = null;
  }

  function apply(theme) {
    document.documentElement.dataset.theme = theme;
    const button = document.getElementById("theme-toggle");
    if (button) {
      const dark = theme === "dark";
      button.setAttribute("aria-pressed", String(dark));
      button.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
    }
    document.dispatchEvent(new Event("themechange"));
  }

  const systemTheme = () => preference.matches ? "dark" : "light";
  apply(saved === "dark" || saved === "light" ? saved : systemTheme());
  document.addEventListener("DOMContentLoaded", () => {
    apply(document.documentElement.dataset.theme);
    document.getElementById("theme-toggle").addEventListener("click", () => {
      saved = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      try {
        localStorage.setItem(key, saved);
      } catch {
        // Theme changes remain active for the current page when storage is unavailable.
      }
      apply(saved);
    });
  });
  preference.addEventListener("change", () => {
    if (saved !== "dark" && saved !== "light") apply(systemTheme());
  });
})();
