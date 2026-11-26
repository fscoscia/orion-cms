/*
 * Loaded only when Wagtail renders a page as the editor's preview: links and forms
 * must not take the preview away from the page being edited.
 */
(() => {
  document.addEventListener(
    "click",
    (event) => {
      const link = event.target.closest("a[href]");
      if (!link) {
        return;
      }
      const url = new URL(link.href, window.location.href);
      const isSamePageAnchor =
        url.hash && url.pathname === window.location.pathname && url.search === "";
      if (!isSamePageAnchor) {
        event.preventDefault();
      }
    },
    true,
  );
  document.addEventListener("submit", (event) => event.preventDefault(), true);
})();

/*
 * The editor's appearance panel (orion.editor): a click on a block tells the editor
 * which one it was, and the block stays outlined. Only inside another window, that is,
 * in the editor's preview: a preview opened on its own (a new tab, a shared link) has
 * nothing to tell and changes nothing.
 */
(() => {
  if (window.parent === window) {
    return;
  }

  const OUTLINE = "2px solid #007d7e";
  let selected = null;

  const wrappers = () => document.querySelectorAll("[data-block-id]");

  const paint = () => {
    wrappers().forEach((wrapper) => {
      const isSelected = wrapper.dataset.blockId === selected;
      wrapper.style.outline = isSelected ? OUTLINE : "";
      wrapper.style.outlineOffset = isSelected ? "-2px" : "";
    });
  };

  const send = (message) => {
    window.parent.postMessage(message, window.location.origin);
  };

  const style = document.createElement("style");
  style.textContent =
    "[data-block-id] { cursor: pointer; } " +
    "[data-block-id]:hover { box-shadow: inset 0 0 0 2px rgb(0 125 126 / 0.4); }";
  document.head.append(style);

  document.addEventListener(
    "click",
    (event) => {
      const wrapper = event.target.closest("[data-block-id]");
      if (!wrapper) {
        return;
      }
      selected = wrapper.dataset.blockId;
      paint();
      send({ type: "orion:block-selected", id: selected });
    },
    true,
  );

  window.addEventListener("message", (event) => {
    if (
      event.origin !== window.location.origin ||
      event.source !== window.parent ||
      event.data?.type !== "orion:select-block"
    ) {
      return;
    }
    selected = event.data.id;
    paint();
  });

  send({ type: "orion:preview-ready" });
})();
