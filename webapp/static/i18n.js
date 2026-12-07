// PASTA Web UI translation loader. Locale strings live in static/locales/*.json.
(function () {
  "use strict";

  const SUPPORTED = ["zh-CN", "en-US"];
  const DEFAULT = "zh-CN";

  function normalize(locale) {
    const raw = String(locale || "").trim().toLowerCase();
    if (!raw) return DEFAULT;
    if (raw.startsWith("zh")) return "zh-CN";
    if (raw.startsWith("en")) return "en-US";
    return DEFAULT;
  }

  window.PASTA_I18N = {
    SUPPORTED,
    DEFAULT,
    messages: {},

    normalize,

    async load(locale) {
      const loc = normalize(locale);
      if (this.messages[loc]) return loc;
      const res = await fetch(`/static/locales/${loc}.json`, { cache: "no-cache" });
      if (!res.ok) throw new Error(`${res.status} ${res.statusText}`);
      const data = await res.json();
      this.messages[loc] = data && typeof data === "object" ? data : {};
      return loc;
    },

    get(locale, key) {
      const loc = normalize(locale);
      const own = this.messages[loc] || {};
      if (Object.prototype.hasOwnProperty.call(own, key)) return own[key];
      const fallback = this.messages[DEFAULT] || {};
      return Object.prototype.hasOwnProperty.call(fallback, key) ? fallback[key] : key;
    },
  };
})();
