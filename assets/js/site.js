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
    navMenu.addEventListener("focusout", event => {
      if (event.relatedTarget && !navMenu.contains(event.relatedTarget) && event.relatedTarget !== navBtn) setOpen(false);
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && navMenu.classList.contains("is-open")) {
        setOpen(false);
        navBtn.focus();
      }
    });
  }

  // Draw back-to-front so the near faces hide the far edges.
  const modes = document.querySelector(".modes");
  if (modes) {
    const cargo = document.querySelector("#cargo");
    const crates = Array.from(cargo.children);
    modes.hidden = false;
    modes.addEventListener("click", (event) => {
      const clicked = event.target.closest("[data-mode]");
      if (!clicked || clicked.getAttribute("aria-pressed") === "true") return;
      const mode = clicked.dataset.mode;
      for (const button of modes.children) {
        button.setAttribute("aria-pressed", String(button === clicked));
      }
      const grouped = mode === "grouped";
      document.querySelector("#diagram-desc").textContent = grouped
        ? "Item 1 is at the entrance. Items 2, 3 and 4 sit together, as do 5 and 6."
        : "Items 3 and 6 sit by the entrance. Items 5 and 6 are at opposite ends.";
      document.querySelector(".comparison").textContent = grouped
        ? "Box 6 moves next to 5. Box 1 is now by the door."
        : "Boxes 5 and 6 sit at opposite ends.";
      const order = grouped ? [6, 5, 4, 3, 2, 1] : [5, 4, 2, 1, 3, 6];
      for (const rank of order) {
        const crate = crates.find(el => Number(el.dataset.rank) === rank);
        const [x, y] = crate.dataset[mode].split(",").map(Number);
        crate.setAttribute("transform", `translate(${x + .58 * y} ${-.29 * x + .57 * y})`);
        cargo.append(crate);
      }
      if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
        cargo.animate([{ opacity: .3, transform: "translateY(-6px)" }, { opacity: 1, transform: "none" }], {duration: 200});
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
      if (!codeEl) return;
      const copy = async () => {
        try {
          await navigator.clipboard.writeText(codeEl.textContent.trim());
        } catch {
          const selection = window.getSelection();
          selection.selectAllChildren(codeEl);
          copyBtn.textContent = "Selected for copying";
          return;
        }
        copyBtn.textContent = "Copied";
        setTimeout(() => {
          copyBtn.textContent = "Copy";
        }, 1600);
      };
      copy();
    }
  });
})();
