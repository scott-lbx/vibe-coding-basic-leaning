/* 動畫圖解元件（不需外部套件，離線可用）
 *
 * 寫法（卡片 Markdown 裡直接放 HTML，區塊內不要有空行）：
 *   <figure class="anim">
 *   <svg viewBox="0 0 720 300">...</svg>
 *   <ol class="anim-steps"><li>第 1 步說明</li><li>第 2 步說明</li></ol>
 *   </figure>
 *
 * SVG 本身畫「最後一步」的樣子；沒有 JS 時讀者看到的就是最後一步。
 * 元素屬性描述前面幾步：
 *   data-s="2"       第 2 步起才出現
 *   data-s="1-2"     只在第 1～2 步出現（最後一步看不到）
 *   data-at="1:-200,0 2:-100,0"  第 1、2 步時位移多少；沒列到的步驟回到原位
 *   data-hl="2"      只在第 2 步加強調（範圍寫 "2-3"）
 * 圖示：<use href="#i-laptop" x="" y="" width="48" height="48"/>，清單見 overrides/partials/anim-sprite.html。
 */
(function () {
  "use strict";



  function parseRange(v, last) {
    // "2" → [2, last]；"1-2" → [1, 2]；"=2" → [2, 2]
    if (!v) return null;
    v = String(v).trim();
    if (v.charAt(0) === "=") { var n = +v.slice(1); return [n, n]; }
    var p = v.split("-");
    return [+p[0], p.length > 1 ? +p[1] : last];
  }

  function parseAt(v) {
    var map = {};
    String(v).trim().split(/\s+/).forEach(function (tok) {
      var m = tok.split(":");
      var xy = m[1].split(",");
      map[+m[0]] = [+xy[0], +(xy[1] || 0)];
    });
    return map;
  }

  function setup(fig) {
    var steps = fig.querySelectorAll(".anim-steps > li");
    var n = steps.length;
    if (!n) return;
    var svg = fig.querySelector("svg");
    var shows = svg.querySelectorAll("[data-s]");
    var moves = svg.querySelectorAll("[data-at]");
    var hls = svg.querySelectorAll("[data-hl]");
    var cur = n, timer = null;

    function go(k) {
      cur = Math.max(1, Math.min(n, k));
      shows.forEach(function (el) {
        var r = parseRange(el.getAttribute("data-s"), n);
        el.classList.toggle("a-off", cur < r[0] || cur > r[1]);
      });
      moves.forEach(function (el) {
        var m = el._at || (el._at = parseAt(el.getAttribute("data-at")));
        var d = m[cur] || [0, 0];
        el.style.transform = "translate(" + d[0] + "px," + d[1] + "px)";
      });
      hls.forEach(function (el) {
        // data-hl 單一數字＝只有那一步（和 data-s 不同）
        var v = el.getAttribute("data-hl");
        var r = parseRange(v.indexOf("-") < 0 ? "=" + v : v, n);
        el.classList.toggle("a-hl", cur >= r[0] && cur <= r[1]);
      });
      steps.forEach(function (li, i) { li.classList.toggle("a-cur", i + 1 === cur); });
      counter.textContent = cur + " / " + n;
    }

    function stop() { if (timer) { clearInterval(timer); timer = null; } play.textContent = "▶ 播放"; }
    function start() {
      stop();
      if (cur >= n) go(1);
      play.textContent = "⏸ 暫停";
      timer = setInterval(function () {
        if (cur >= n) { stop(); return; }
        go(cur + 1);
      }, 2600);
    }

    var bar = document.createElement("div");
    bar.className = "anim-bar";
    var prev = btn("◀", "上一步", function () { stop(); go(cur - 1); });
    var play = btn("▶ 播放", "從頭播放", function () { timer ? stop() : start(); });
    var next = btn("▶", "下一步", function () { stop(); go(cur + 1); });
    var counter = document.createElement("span");
    counter.className = "anim-count";
    bar.append(prev, play, next, counter);
    fig.insertBefore(bar, svg.nextSibling);
    steps.forEach(function (li, i) {
      li.addEventListener("click", function () { stop(); go(i + 1); });
    });

    fig.classList.add("anim-ready");
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) { go(n); return; }
    go(1);
    // 捲到畫面中才自動播一次
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { io.disconnect(); setTimeout(start, 600); }
      });
    }, { threshold: 0.5 });
    io.observe(fig);
  }

  function btn(label, title, fn) {
    var b = document.createElement("button");
    b.type = "button";
    b.textContent = label;
    b.title = title;
    b.addEventListener("click", fn);
    return b;
  }

  function init() {
    document.querySelectorAll("figure.anim:not(.anim-ready)").forEach(setup);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
