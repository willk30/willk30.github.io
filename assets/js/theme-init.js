(() => {
  const readTheme = () => {
    try {
      return window.localStorage.getItem("theme");
    } catch {
      return null;
    }
  };
  const saved = readTheme();
  const setting = saved === "dark" || saved === "light" || saved === "system" ? saved : "light";
  const resolved =
    setting === "system"
      ? window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches
        ? "dark"
        : "light"
      : setting;
  document.documentElement.setAttribute("data-theme-setting", setting);
  document.documentElement.setAttribute("data-theme", resolved);
})();
