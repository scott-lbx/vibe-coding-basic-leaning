/* 網站外框的小功能：深色模式、窄螢幕目錄開關、側欄捲到目前頁、程式碼複製鈕、同名分頁連動。
   tools/build.py 每頁都引用；動畫圖解在 docs/javascripts/anim.js。 */
(function () {
  var body = document.body;

  // 深色模式：記住上次的選擇；沒選過就跟著系統
  var toggle = document.getElementById("scheme-toggle");
  function apply(scheme) {
    body.setAttribute("data-md-color-scheme", scheme);
    if (toggle) {
      toggle.textContent = scheme === "slate" ? "淺色" : "深色";
      toggle.setAttribute("aria-label", scheme === "slate" ? "切換成淺色" : "切換成深色");
    }
  }
  apply(body.getAttribute("data-md-color-scheme") || "default");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var next = body.getAttribute("data-md-color-scheme") === "slate" ? "default" : "slate";
      apply(next);
      try { localStorage.setItem("color-scheme", next); } catch (e) {}
    });
  }

  // 窄螢幕：☰ 打開／關上目錄
  var navBtn = document.getElementById("nav-toggle");
  if (navBtn) {
    navBtn.addEventListener("click", function () {
      var open = body.classList.toggle("nav-open");
      navBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // 側欄捲到目前這一頁
  var side = document.querySelector(".side");
  var on = side && side.querySelector("a.on");
  if (on) side.scrollTop = on.offsetTop - side.clientHeight / 2;

  // 程式碼區塊右上角的「複製」
  function copyText(text, done) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () {});
      return;
    }
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { if (document.execCommand("copy")) done(); } catch (e) {}
    document.body.removeChild(ta);
  }
  document.querySelectorAll(".md-typeset pre > code").forEach(function (code) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy";
    btn.textContent = "複製";
    btn.addEventListener("click", function () {
      copyText(code.innerText.replace(/\n$/, ""), function () {
        btn.textContent = "已複製";
        setTimeout(function () { btn.textContent = "複製"; }, 1500);
      });
    });
    code.parentNode.appendChild(btn);
  });

  // 分頁連動：點「Git Bash」，同一頁其他分頁組也切到「Git Bash」
  document.addEventListener("change", function (e) {
    var input = e.target;
    if (!input.matches || !input.matches(".tabbed-set > input")) return;
    var label = document.querySelector('label[for="' + input.id + '"]');
    if (!label) return;
    var name = label.textContent.trim();
    document.querySelectorAll(".tabbed-labels > label").forEach(function (l) {
      if (l.textContent.trim() !== name) return;
      var other = document.getElementById(l.htmlFor);
      if (other && !other.checked) other.checked = true;
    });
  });
})();
