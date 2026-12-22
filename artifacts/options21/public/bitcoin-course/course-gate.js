(function () {
  "use strict";

  var SALT = "options21-course-v1:";
  var EXPECTED_HASH = "3e4fa9f49a404764ba1330deacc984866b7e7f09959891c9da58ecde75a73811";
  var SESSION_KEY = "options21-bitcoin-course-access-v1";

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
    if (!isUnlocked()) return;
    var header =
      document.querySelector("header.top") ||
      document.querySelector("header.topbar") ||
      document.querySelector("header") ||
      document.querySelector("nav.topbar");
    if (!header || header.querySelector(".course-lock-btn")) return;

    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "course-lock-btn";
    btn.textContent = "Lock";
    btn.title = "Lock the Bitcoin Course on this browser";
    btn.setAttribute("aria-label", "Lock the Bitcoin Course");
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
      lockCourse();
      window.location.replace(courseRootUrl.href);
    });

    // Bitcoin Course pages: root index has a direct-child .tag; subpages have a
    // direct-child nav (.top-nav / .nav-links). Group the Lock button with
    // whichever sits on the right so the header layout stays balanced.
    var anchor = null;
    var tag = header.querySelector(".tag");
    if (tag && tag.parentNode === header) {
      anchor = tag;
    } else {
      var navs = header.querySelectorAll(":scope > nav");
      if (navs.length) anchor = navs[navs.length - 1];
    }
    if (anchor) {
      var wrap = document.createElement("div");
      wrap.className = "course-lock-wrap";
      wrap.style.cssText = "display:flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:flex-end;";
      header.insertBefore(wrap, anchor);
      wrap.appendChild(anchor);
      wrap.appendChild(btn);
    } else {
      header.appendChild(btn);
    }
  }

  var isGuardPage = Boolean(currentScript && currentScript.hasAttribute("data-course-guard"));
  if (isGuardPage && !isUnlocked()) {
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

  if (isGuardPage) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", attachLockButton);
    } else {
      attachLockButton();
    }
  }

  window.Options21CourseGate = {
    isUnlocked: isUnlocked,
    verifyPassword: verifyPassword,
    lockCourse: lockCourse,
    resolveSafeNext: resolveSafeNext,
    attachLockButton: attachLockButton,
    courseRootHref: courseRootUrl.href,
  };
})();
