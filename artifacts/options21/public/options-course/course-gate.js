(function () {
  "use strict";

  var SALT = "options21-course-v1:";
  var EXPECTED_HASH = "3e4fa9f49a404764ba1330deacc984866b7e7f09959891c9da58ecde75a73811";
  var SESSION_KEY = "options21-us-options-course-access-v1";
  // Live group: this password opens the Pathway 1 workbook, its tools and the recordings page.
  // The existing full-course password opens the library and this workbook.
  var LIVE_HASH = "65e4f9deeaebfacacbdf7eccbd8fadd5bd21a1e0fb8e5e9f1018f2c988918b82";
  var LIVE_KEY = "options21-us-options-live-group-access-v1";

  var currentScript = document.currentScript;
  var courseRootUrl = currentScript && currentScript.src
    ? new URL("./", currentScript.src)
    : new URL("./", window.location.href);

  function isUnlocked() {
    try {
      return window.sessionStorage.getItem(SESSION_KEY) === EXPECTED_HASH;
    } catch (_) {
      return false;
    }
  }

  function setUnlocked() {
    try {
      window.sessionStorage.setItem(SESSION_KEY, EXPECTED_HASH);
    } catch (_) {}
  }

  function lockCourse() {
    try {
      window.sessionStorage.removeItem(SESSION_KEY);
    } catch (_) {}
  }

  function hasLive() {
    try {
      return isUnlocked() || window.sessionStorage.getItem(LIVE_KEY) === LIVE_HASH;
    } catch (_) {
      return false;
    }
  }

  function hasRecordings() {
    try {
      return window.sessionStorage.getItem(LIVE_KEY) === LIVE_HASH;
    } catch (_) {
      return false;
    }
  }

  // The two access grants are stored separately and can be combined.
  function hasAccess(level) {
    if (level === "recordings") return hasRecordings();
    if (level === "p1" || level === "shared") return hasLive();
    if (level === "full") return isUnlocked();
    return false;
  }

  function accessState() {
    return { full: isUnlocked(), p1: hasLive(), recordings: hasRecordings() };
  }

  function levelForUrl(href) {
    if (!href) return null;
    try {
      var url = new URL(href, courseRootUrl);
      if (url.origin !== courseRootUrl.origin || url.pathname.indexOf(courseRootUrl.pathname) !== 0) return null;
      var rel = decodeURIComponent(url.pathname.slice(courseRootUrl.pathname.length));
      if (rel === "pathways/covered-calls-and-puts/recordings.html") return "recordings";
      if (rel.indexOf("pathways/covered-calls-and-puts/") === 0) return "p1";
      if (rel.indexOf("pathways/shared/") === 0) return "shared";
      return "full";
    } catch (_) {
      return null;
    }
  }

  function lockAll() {
    lockCourse();
    try {
      window.sessionStorage.removeItem(LIVE_KEY);
    } catch (_) {}
  }

  async function hashPassword(value) {
    var bytes = new TextEncoder().encode(SALT + value);
    var digest = await window.crypto.subtle.digest("SHA-256", bytes);
    return Array.from(new Uint8Array(digest), function (b) {
      return b.toString(16).padStart(2, "0");
    }).join("");
  }

  async function verifyPassword(value) {
    var hash = await hashPassword(value);
    if (hash === EXPECTED_HASH) {
      setUnlocked();
      return true;
    }
    return false;
  }

  async function verifyAnyPassword(value) {
    var hash = await hashPassword(value);
    if (hash === EXPECTED_HASH) {
      setUnlocked();
      return { ok: true, granted: ["full"] };
    }
    if (hash === LIVE_HASH) {
      try {
        window.sessionStorage.setItem(LIVE_KEY, LIVE_HASH);
      } catch (_) {}
      return { ok: true, granted: ["p1"] };
    }
    return { ok: false, granted: [] };
  }

  function resolveSafeNext(rawNext) {
    if (!rawNext || typeof rawNext !== "string") return null;
    if (/^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|\/\/|\/|\\)/.test(rawNext)) return null;
    try {
      var target = new URL(rawNext, courseRootUrl);
      if (
        target.origin === courseRootUrl.origin &&
        target.pathname.indexOf(courseRootUrl.pathname) === 0
      ) {
        return target.href;
      }
    } catch (_) {}
    return null;
  }

  function attachLockButton() {
    if (!isUnlocked() && !hasLive()) return;
    var header = document.querySelector("header.top");
    if (!header || header.querySelector(".course-lock-btn")) return;

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "course-lock-btn";
    btn.textContent = "Lock";
    btn.title = "Lock the US Options Course on this browser";
    btn.setAttribute("aria-label", "Lock the US Options Course");
    btn.style.cssText =
      "margin-left:12px;background:transparent;color:#BCC5D6;border:1px solid #2A3045;border-radius:6px;padding:4px 10px;font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.06em;text-transform:uppercase;cursor:pointer;";
    btn.addEventListener("mouseenter", function () {
      btn.style.borderColor = "#F59E0B";
      btn.style.color = "#FBBF24";
    });
    btn.addEventListener("mouseleave", function () {
      btn.style.borderColor = "#2A3045";
      btn.style.color = "#BCC5D6";
    });
    btn.addEventListener("click", function () {
      lockAll();
      window.location.replace(courseRootUrl.href);
    });

    var tag = header.querySelector(".tag");
    if (tag && tag.parentNode === header) {
      var wrap = document.createElement("div");
      wrap.style.cssText = "display:flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:flex-end;";
      header.insertBefore(wrap, tag);
      wrap.appendChild(tag);
      wrap.appendChild(btn);
    } else {
      header.appendChild(btn);
    }
  }

  var isGuardPage = Boolean(currentScript && currentScript.hasAttribute("data-course-guard"));
  var pathwayGuard = currentScript ? currentScript.getAttribute("data-pathway-guard") : null;
  var guardLevel = isGuardPage ? "full" : (pathwayGuard !== null ? pathwayGuard : null);
  if (guardLevel !== null && !hasAccess(guardLevel)) {
    document.documentElement.style.visibility = "hidden";
    var currentUrl = new URL(window.location.href);
    var nextParam = "";
    if (
      currentUrl.origin === courseRootUrl.origin &&
      currentUrl.pathname.indexOf(courseRootUrl.pathname) === 0
    ) {
      var rel =
        currentUrl.pathname.slice(courseRootUrl.pathname.length) +
        currentUrl.search +
        currentUrl.hash;
      if (rel && rel !== "index.html") {
        nextParam = "?next=" + encodeURIComponent(rel);
      }
    }
    window.location.replace(new URL("index.html", courseRootUrl).href + nextParam);
    return;
  }

  if (guardLevel !== null) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", attachLockButton);
    } else {
      attachLockButton();
    }
  }

  window.addEventListener("pageshow", function (event) {
    if (event.persisted) window.location.reload();
  });

  window.Options21CourseGate = {
    isUnlocked: isUnlocked,
    verifyPassword: verifyPassword,
    lockCourse: lockCourse,
    resolveSafeNext: resolveSafeNext,
    attachLockButton: attachLockButton,
    verifyAnyPassword: verifyAnyPassword,
    hasAccess: hasAccess,
    accessState: accessState,
    levelForUrl: levelForUrl,
    lockAll: lockAll,
    courseRootHref: courseRootUrl.href,
  };
})();
