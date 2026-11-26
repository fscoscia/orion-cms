/*
 * The appearance panel of the editor's preview: a click on a block of the preview opens
 * it, and what changes here is written into the block's fields of the page form. It
 * saves nothing: drafts, publishing, permissions and validation stay the editor's.
 */
(() => {
  const NARROW_SCREEN = 800;
  const FIELDS = [
    "background_color",
    "text_color",
    "title_size",
    "text_size",
    "spacing",
  ];
  // The limits of the size fields (the form validates them too).
  const SIZES = { title_size: [16, 120], text_size: [12, 32] };
  const COLORS = ["background_color", "text_color"];
  const labels = document.currentScript.dataset;

  let panel = null;
  let selected = null;
  let timer = null;

  const previewFrames = () => [...document.querySelectorAll(".w-preview__iframe")];

  // The block's own fields in the page form, found again each time: moving or adding
  // blocks renames them.
  const blockFields = (id) => {
    const block = document.querySelector(`[data-contentpath="${CSS.escape(id)}"]`);
    if (!block) {
      return null;
    }
    const inputs = [...block.querySelectorAll("input[name], select[name]")];
    const fields = {};
    for (const name of FIELDS) {
      const pattern = new RegExp(`^\\w+-\\d+-value-${name}$`);
      const input = inputs.find((candidate) => pattern.test(candidate.name));
      if (!input || input.disabled || input.readOnly) {
        return null;
      }
      fields[name] = input;
    }
    const prefix = fields.spacing.name.replace(/-value-spacing$/, "");
    const deleted = document.querySelector(`input[name="${prefix}-deleted"]`);
    return deleted && deleted.value ? null : { block, fields };
  };

  const tell = (id) => {
    for (const frame of previewFrames()) {
      frame.contentWindow?.postMessage(
        { type: "orion:select-block", id },
        window.location.origin,
      );
    }
  };

  const element = (tag, attributes = {}, ...children) => {
    const node = document.createElement(tag);
    for (const [name, value] of Object.entries(attributes)) {
      node.setAttribute(name, value);
    }
    node.append(...children);
    return node;
  };

  const write = (name, value) => {
    const found = selected && blockFields(selected);
    if (!found) {
      return;
    }
    const input = found.fields[name];
    if (input.value === value) {
      return;
    }
    input.value = value;
    input.dispatchEvent(new Event("input", { bubbles: true }));
    input.dispatchEvent(new Event("change", { bubbles: true }));
  };

  const control = (name, source) => {
    const id = `orion-panel-${name.replace("_", "-")}`;
    const label = element("label", { for: id }, labels[toCamel(name)]);
    let input;
    let body;
    if (COLORS.includes(name)) {
      input = element("input", {
        type: "text",
        id,
        maxlength: "7",
        placeholder: labels.empty,
        autocomplete: "off",
        spellcheck: "false",
      });
      const picker = element("input", {
        type: "color",
        class: "orion-color__picker",
        "aria-label": `${labels.pick}: ${labels[toCamel(name)]}`,
      });
      // The same markup as the form's color widget, set up by color.js.
      body = element(
        "div",
        { class: "orion-color", "data-orion-color": "" },
        input,
        picker,
      );
    } else if (name in SIZES) {
      input = element("input", {
        type: "number",
        id,
        min: source.min || String(SIZES[name][0]),
        max: source.max || String(SIZES[name][1]),
        step: "1",
        placeholder: labels.empty,
      });
      body = input;
    } else {
      input = element("select", { id });
      input.append(...[...source.options].map((option) => option.cloneNode(true)));
      body = input;
    }
    input.dataset.field = name;
    input.addEventListener("input", () => write(name, input.value.trim()));
    input.addEventListener("change", () => write(name, input.value.trim()));
    return element("div", { class: "orion-panel__field" }, label, body);
  };

  const toCamel = (name) =>
    name.replace(/_(\w)/g, (_match, letter) => letter.toUpperCase());

  const close = () => {
    window.clearInterval(timer);
    panel?.remove();
    panel = null;
    selected = null;
    tell(null);
  };

  // Keeps the panel in step with the form, which can change on its own.
  const sync = () => {
    const found = selected && blockFields(selected);
    const visible = previewFrames().some((frame) => frame.getClientRects().length);
    if (!panel || !found || !visible) {
      close();
      return;
    }
    for (const input of panel.querySelectorAll("[data-field]")) {
      const value = found.fields[input.dataset.field].value;
      if (input !== document.activeElement && input.value !== value) {
        input.value = value;
        // The color picker beside a text follows it.
        const picker = input.parentElement.querySelector('input[type="color"]');
        if (picker) {
          picker.value = /^#[0-9a-f]{6}$/i.test(value) ? value : "#000000";
        }
      }
    }
  };

  const open = (id) => {
    const found = blockFields(id);
    if (!found) {
      close();
      return;
    }
    window.clearInterval(timer);
    panel?.remove();
    selected = id;

    const heading = found.block.querySelector("[data-panel-heading-text], h2, h3");
    const title = (heading?.closest("h2, h3") || heading)?.innerText.split("\n")[0];
    const closeButton = element(
      "button",
      { type: "button", class: "orion-panel__close", "aria-label": labels.close },
      "×",
    );
    closeButton.addEventListener("click", close);
    const clear = element(
      "button",
      { type: "button", class: "button button-small button-secondary" },
      labels.clear,
    );
    clear.addEventListener("click", () => {
      for (const name of FIELDS) {
        write(name, "");
      }
      sync();
    });

    panel = element(
      "section",
      {
        class: "orion-panel",
        role: "dialog",
        "aria-labelledby": "orion-panel-title",
        tabindex: "-1",
      },
      element(
        "header",
        { class: "orion-panel__header" },
        element(
          "h2",
          { id: "orion-panel-title", class: "orion-panel__title" },
          title ? `${labels.title}: ${title}` : labels.title,
        ),
        closeButton,
      ),
      ...FIELDS.map((name) => control(name, found.fields[name])),
      clear,
    );
    panel.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        event.stopPropagation();
        close();
      }
    });
    // Outside the form, so its inputs are never sent with the page.
    document.body.append(panel);
    sync();
    panel?.focus();
    tell(id);
    timer = window.setInterval(sync, 300);
  };

  window.addEventListener("message", (event) => {
    const fromPreview = previewFrames().some(
      (frame) => frame.contentWindow === event.source,
    );
    if (event.origin !== window.location.origin || !fromPreview) {
      return;
    }
    if (event.data?.type === "orion:preview-ready" && selected) {
      tell(selected);
    } else if (event.data?.type === "orion:block-selected") {
      if (window.innerWidth >= NARROW_SCREEN) {
        open(String(event.data.id));
      }
    }
  });
})();
