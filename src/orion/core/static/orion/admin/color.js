/* A color field: the text input is the value; the color picker and the contrast
   report follow it. The contrast report informs and never blocks saving. */
(function () {
  var HEX = /^#[0-9a-fA-F]{6}$/;

  function luminance(hex) {
    var channels = [1, 3, 5].map(function (index) {
      var value = parseInt(hex.slice(index, index + 2), 16) / 255;
      return value <= 0.04045 ? value / 12.92 : Math.pow((value + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2];
  }

  function contrastWithWhite(hex) {
    return 1.05 / (luminance(hex) + 0.05);
  }

  function setup(root) {
    if (root.dataset.orionColorReady) return;
    root.dataset.orionColorReady = "1";
    var text = root.querySelector('input[type="text"]');
    var picker = root.querySelector('input[type="color"]');
    var report = root.querySelector(".orion-color__contrast");

    function refresh() {
      var value = text.value.trim();
      var valid = HEX.test(value);
      if (valid) picker.value = value.toLowerCase();
      if (!report) return;
      if (!valid) {
        report.hidden = true;
        return;
      }
      var low = contrastWithWhite(value) < 4.5;
      report.dataset.level = low ? "low" : "good";
      report.textContent = low ? root.dataset.contrastLow : root.dataset.contrastGood;
      report.hidden = false;
    }

    // The text is the value of the field: tell whoever listens to it that it changed.
    ["input", "change"].forEach(function (type) {
      picker.addEventListener(type, function () {
        text.value = picker.value;
        text.dispatchEvent(new Event(type, { bubbles: true }));
      });
    });
    text.addEventListener("input", refresh);
    refresh();
  }

  function init() {
    document.querySelectorAll("[data-orion-color]").forEach(setup);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
  // Blocks added later in the editor (StreamField) are set up when they appear.
  new MutationObserver(init).observe(document.documentElement, {
    childList: true,
    subtree: true,
  });
})();
