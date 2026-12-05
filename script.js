(function () {
  var LANGS = ["fr", "en"];

  function initialLang() {
    var stored = null;
    try { stored = localStorage.getItem("lang"); } catch (e) { /* storage blocked */ }
    if (LANGS.indexOf(stored) >= 0) return stored;
    return (navigator.language || "fr").slice(0, 2) === "en" ? "en" : "fr";
  }

  function setLang(lang) {
    var dict = window.I18N[lang];
    document.documentElement.lang = lang;
    document.title = dict["meta.title"];
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      el.textContent = dict[el.dataset.i18n];
    });
    document.querySelectorAll("[data-i18n-alt]").forEach(function (el) {
      el.alt = dict[el.dataset.i18nAlt];
    });
    LANGS.forEach(function (l) {
      var b = document.getElementById("lang-" + l);
      if (b) b.setAttribute("aria-pressed", String(l === lang));
    });
    try { localStorage.setItem("lang", lang); } catch (e) { /* storage blocked */ }
  }

  window.setLang = setLang;
  window.initialLang = initialLang;

  LANGS.forEach(function (l) {
    var b = document.getElementById("lang-" + l);
    if (b) b.addEventListener("click", function () { setLang(l); });
  });
  var dlg = document.getElementById("zoom");
  document.querySelectorAll("img.zoom").forEach(function (img) {
    img.addEventListener("click", function () {
      var big = document.createElement("img");
      big.src = img.src;
      big.alt = img.alt;
      dlg.replaceChildren(big);
      dlg.showModal();
    });
  });
  dlg.addEventListener("click", function () { dlg.close(); });

  setLang(initialLang());
})();
