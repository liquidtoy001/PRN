(() => {
  const outline = document.querySelector("nav.chapter-outline");
  const menu = outline.querySelector("details");
  const currentName = menu.querySelector(".current-name");
  const links = Array.from(menu.querySelectorAll("a[data-nav-index]"));
  const narrow = window.matchMedia("(max-width: 780px)");

  function syncSelection() {
    const target = document.querySelector("main [data-nav-index]:target");
    const index = target?.dataset.navIndex;
    let selected;
    for (const link of links) {
      if (link.dataset.navIndex === index) {
        link.setAttribute("aria-current", "location");
        selected = link;
      } else {
        link.removeAttribute("aria-current");
      }
    }
    currentName.textContent = selected?.textContent || "";
    if (!selected || !menu.open || !selected.getClientRects().length) return;
    const bounds = outline.getBoundingClientRect();
    const item = selected.getBoundingClientRect();
    if (item.top < bounds.top) outline.scrollTop += item.top - bounds.top - 8;
    if (item.bottom > bounds.bottom) outline.scrollTop += item.bottom - bounds.bottom + 8;
  }

  function setMenuLayout() {
    menu.open = !narrow.matches;
  }

  setMenuLayout();
  syncSelection();
  narrow.addEventListener("change", setMenuLayout);
  window.addEventListener("pageshow", syncSelection);
  window.addEventListener("hashchange", syncSelection);
  menu.addEventListener("toggle", syncSelection);
  menu.addEventListener("change", syncSelection);
  menu.addEventListener("click", event => {
    if (narrow.matches && event.target.closest("a[data-nav-index]")) menu.open = false;
  });
})();
