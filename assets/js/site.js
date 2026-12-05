(() => {
  const root = document.documentElement;
  const order = ["light", "dark", "system"];
  const darkMedia = window.matchMedia("(prefers-color-scheme: dark)");

  const saveTheme = (setting) => {
    try {
      window.localStorage.setItem("theme", setting);
    } catch {
      // Ignore storage failures when cookies or localStorage are blocked.
    }
  };

  const resolveTheme = (setting) => {
    if (setting === "system") return darkMedia.matches ? "dark" : "light";
    return setting;
  };

  const applyTheme = (setting) => {
    const resolved = resolveTheme(setting);
    saveTheme(setting);
    root.setAttribute("data-theme-setting", setting);
    root.setAttribute("data-theme", resolved);
    const btn = document.getElementById("theme-toggle");
    if (btn) {
      btn.setAttribute("aria-label", `Theme: ${setting} (click to switch)`);
      btn.setAttribute("title", `Theme: ${setting}`);
    }
  };

  const themeBtn = document.getElementById("theme-toggle");
  if (themeBtn) {
    applyTheme(root.getAttribute("data-theme-setting") || "light");
    themeBtn.addEventListener("click", () => {
      const current = root.getAttribute("data-theme-setting") || "light";
      const next = order[(order.indexOf(current) + 1) % order.length];
      applyTheme(next);
    });
    darkMedia.addEventListener("change", () => {
      if ((root.getAttribute("data-theme-setting") || "light") === "system") {
        applyTheme("system");
      }
    });
  }

  // Mobile menu toggle
  const navBtn = document.getElementById("nav-toggle");
  const navMenu = document.getElementById("site-nav");
  if (navBtn && navMenu) {
    const setOpen = (open) => {
      navBtn.setAttribute("aria-expanded", String(open));
      navMenu.classList.toggle("is-open", open);
    };
    navBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      setOpen(navBtn.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("click", (e) => {
      if (navMenu.classList.contains("is-open") && !navMenu.contains(e.target) && e.target !== navBtn) {
        setOpen(false);
      }
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && navMenu.classList.contains("is-open")) {
        setOpen(false);
        navBtn.focus();
      }
    });
  }

  // BibTeX toggles and copy
  document.addEventListener("click", (e) => {
    const toggleBtn = e.target.closest("[data-bib-toggle]");
    if (toggleBtn) {
      const target = document.getElementById(toggleBtn.getAttribute("data-bib-toggle"));
      if (target) {
        const opening = target.hasAttribute("hidden");
        if (opening) {
          target.removeAttribute("hidden");
        } else {
          target.setAttribute("hidden", "");
        }
        toggleBtn.setAttribute("aria-expanded", String(opening));
      }
      return;
    }

    const copyBtn = e.target.closest("[data-bib-copy]");
    if (copyBtn) {
      const codeEl = document.getElementById(copyBtn.getAttribute("data-bib-copy"));
      if (!codeEl || !navigator.clipboard) return;
      navigator.clipboard.writeText(codeEl.textContent.trim()).then(() => {
        const prev = copyBtn.textContent;
        copyBtn.textContent = "Copied";
        setTimeout(() => {
          copyBtn.textContent = prev;
        }, 1600);
      });
    }
  });
})();
