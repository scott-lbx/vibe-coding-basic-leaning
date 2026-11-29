/* 動畫圖解元件（不需外部套件，離線可用）
 *
 * 單一視圖（卡片 Markdown 裡直接放 HTML，區塊內不要有空行）：
 *   <figure class="anim">
 *   <svg viewBox="0 0 720 300">...</svg>
 *   <ol class="anim-steps"><li>第 1 步說明</li>...</ol>
 *   </figure>
 *
 * 兩個視圖（上方出現切換鈕；讀者選過的視圖全站記住）：
 *   <figure class="anim">
 *   <div class="anim-view" data-label="簡易觀念"> svg ＋ ol </div>
 *   <div class="anim-view" data-label="實際操作（VS Code）"> svg ＋ ol </div>
 *   </figure>
 *   「實際操作」視圖用 class="vsc" 的重繪介面元件，見 docs/stylesheets/extra.css。
 *
 * SVG 本身畫「最後一步」的樣子；沒有 JS 時讀者看到的就是最後一步。
 * 元素屬性描述前面幾步：
 *   data-s="2"       第 2 步起才出現
 *   data-s="1-2"     只在第 1～2 步出現
 *   data-s="=2"      只在第 2 步出現
 *   data-at="1:-200,0 2:-100,0"  第 1、2 步時位移多少；沒列到的步驟回到原位
 *   data-hl="2"      只在第 2 步加強調（範圍寫 "2-3"）
 * 圖示：<use xlink:href="#i-file" x="" y="" width="48" height="48"/>，清單見 overrides/partials/anim-sprite.html。
 *
 * 手機上圖框（.anim-scroll）可以左右捲動時，每換一步會把這一步的重點捲到圖框中間：
 * 有 data-hl 強調中的元素就取它，沒有就取 data-s 從這一步開始出現的元素。
 */
(function () {
  "use strict";

  var VIEW_KEY = "anim-view";
  var figCount = 0;

  function parseRange(v, last) {
    // "2" → [2, last]；"1-2" → [1, 2]；"=2" → [2, 2]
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

  function btn(label, title, fn) {
    var b = document.createElement("button");
    b.type = "button";
    b.textContent = label;
    b.title = title;
    b.addEventListener("click", fn);
    return b;
  }

  /* 一個視圖：一張 SVG＋一串步驟。回傳 {start, stop, reset}。 */
  function makePlayer(view) {
    var steps = view.querySelectorAll(".anim-steps > li");
    var n = steps.length;
    var svg = view.querySelector("svg");
    if (!n || !svg) return null;
    var shows = svg.querySelectorAll("[data-s]");
    var moves = svg.querySelectorAll("[data-at]");
    var hls = svg.querySelectorAll("[data-hl]");
    var cur = n, timer = null;

    // SVG 包一層可橫向捲動的框（手機上圖保持可讀寬度）；步驟與按鈕留在框外
    var wrap = document.createElement("div");
    wrap.className = "anim-scroll";
    svg.parentNode.insertBefore(wrap, svg);
    wrap.appendChild(svg);

    var bar = document.createElement("div");
    bar.className = "anim-bar";
    var prev = btn("‹ 上一步", "上一步", function () { stop(); go(cur - 1); });
    var play = btn("▶ 播放", "播放；在最後一步時從第 1 步開始", function () { timer ? stop() : start(); });
    var next = btn("下一步 ›", "下一步", function () { stop(); go(cur + 1); });
    var counter = document.createElement("span");
    counter.className = "anim-count";
    counter.setAttribute("aria-live", "polite");
    bar.append(prev, play, next, counter);
    wrap.parentNode.insertBefore(bar, wrap.nextSibling);
    steps.forEach(function (li, i) {
      li.tabIndex = 0;
      li.addEventListener("click", function () { stop(); go(i + 1); });
      li.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); stop(); go(i + 1); }
      });
    });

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
        var r = parseRange(v.indexOf("-") < 0 && v.charAt(0) !== "=" ? "=" + v : v, n);
        el.classList.toggle("a-hl", cur >= r[0] && cur <= r[1]);
      });
      steps.forEach(function (li, i) {
        li.classList.toggle("a-cur", i + 1 === cur);
        if (i + 1 === cur) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current");
      });
      counter.textContent = "第 " + cur + " / " + n + " 步";
      prev.disabled = cur <= 1;
      next.disabled = cur >= n;
      follow();
    }

    /* 元素在這一步「結束後」的橫向範圍（viewBox 單位）；沒有形狀回傳 null。
       data-at 的位移有過場，當下量畫面會量到移動前的位置，所以用 getBBox
       加上自己與上層在這一步的 data-at 位移。 */
    function spanX(el) {
      var b = el.getBBox(), dx = 0;
      if (!b.width && !b.height) return null;
      for (var a = el; a && a !== svg; a = a.parentNode) {
        if (!a.hasAttribute("data-at")) continue;
        var m = a._at || (a._at = parseAt(a.getAttribute("data-at")));
        dx += (m[cur] || [0, 0])[0];
      }
      return [b.x + dx, b.x + b.width + dx];
    }

    /* 圖框可以橫向捲動時（手機），把這一步的重點捲到圖框中間：先取強調中的元素（.a-hl），
       沒有就取這一步剛出現的元素。只動圖框自己的捲動位置，不捲整頁；每一步都重新計算，
       讀者手動捲過也照樣對位。圖框不能捲（桌面、視圖還沒顯示）時不做任何事。 */
    function follow() {
      var room = wrap.scrollWidth - wrap.clientWidth;
      if (room < 1) return;
      var targets = [];
      hls.forEach(function (el) {
        if (el.classList.contains("a-hl") && !el.closest(".a-off")) targets.push(el);
      });
      if (!targets.length) shows.forEach(function (el) {
        if (parseRange(el.getAttribute("data-s"), n)[0] === cur && !el.closest(".a-off")) targets.push(el);
      });
      var lo = Infinity, hi = -Infinity, ctm;
      try {
        ctm = svg.getScreenCTM();
        targets.forEach(function (el) {
          var r = spanX(el);
          if (r) { lo = Math.min(lo, r[0]); hi = Math.max(hi, r[1]); }
        });
      } catch (e) { return; }
      if (!ctm || hi < lo) return;
      // viewBox 座標 → 圖框內容的橫向位置（捲到一半時 ctm.e 與 scrollLeft 互相抵消）
      var mid = ctm.a * (lo + hi) / 2 + ctm.e - wrap.getBoundingClientRect().left + wrap.scrollLeft;
      var left = Math.max(0, Math.min(room, Math.round(mid - wrap.clientWidth / 2)));
      var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (calm || !("scrollBehavior" in document.documentElement.style)) wrap.scrollLeft = left;
      else wrap.scrollTo({ left: left, behavior: "smooth" });
    }
    function stop() {
      if (timer) { clearInterval(timer); timer = null; }
      play.textContent = "▶ 播放";
    }
    function start() {
      stop();
      if (cur >= n) go(1);
      play.textContent = "⏸ 暫停";
      timer = setInterval(function () {
        go(cur + 1);
        if (cur >= n) stop();  // 到最後一步立刻變回「播放」，不再多等一輪
      }, 2600);
    }
    return { start: start, stop: stop, go: go, n: n };
  }

  function setup(fig) {
    var views = fig.querySelectorAll(":scope > .anim-view");
    var list = views.length ? Array.prototype.slice.call(views) : [fig];
    var players = list.map(makePlayer);
    if (players.every(function (p) { return !p; })) return;
    fig.classList.add("anim-ready");

    var active = 0;
    var tabs = [];
    function show(i, autoplay) {
      players.forEach(function (p) { if (p) p.stop(); });
      active = i;
      list.forEach(function (v, j) { v.hidden = views.length > 0 && j !== i; });
      tabs.forEach(function (t, j) {
        t.classList.toggle("a-tab-on", j === i);
        t.setAttribute("aria-selected", j === i);
        t.tabIndex = j === i ? 0 : -1;
      });
      var p = players[i];
      if (!p) return;
      if (autoplay) { p.go(1); p.start(); } else p.go(reduce ? p.n : 1);
    }

    if (views.length > 1) {
      var bar = document.createElement("div");
      bar.className = "anim-tabs";
      bar.setAttribute("role", "tablist");
      var uid = "anim-" + (++figCount);
      list.forEach(function (v, i) {
        var label = v.getAttribute("data-label") || "視圖 " + (i + 1);
        var t = btn(label, "切換到「" + label + "」", function () {
          try { localStorage.setItem(VIEW_KEY, v.getAttribute("data-label")); } catch (e) {}
          show(i, true);
        });
        t.setAttribute("role", "tab");
        t.id = uid + "-tab-" + i;
        v.id = uid + "-view-" + i;
        v.setAttribute("role", "tabpanel");
        v.setAttribute("aria-labelledby", t.id);
        t.setAttribute("aria-controls", v.id);
        // 方向鍵在兩個分頁之間移動
        t.addEventListener("keydown", function (e) {
          if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
          var j = (i + (e.key === "ArrowRight" ? 1 : list.length - 1)) % list.length;
          tabs[j].focus(); tabs[j].click();
        });
        tabs.push(t);
        bar.append(t);
      });
      fig.insertBefore(bar, fig.firstChild);
      var saved = null;
      try { saved = localStorage.getItem(VIEW_KEY); } catch (e) {}
      list.forEach(function (v, i) { if (saved && v.getAttribute("data-label") === saved) active = i; });
    }

    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    show(active, false);
    if (reduce || !("IntersectionObserver" in window)) return;
    // 捲到畫面中才自動播一次
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          io.disconnect();
          setTimeout(function () { if (players[active]) players[active].start(); }, 600);
        }
      });
    }, { threshold: 0.4 });
    io.observe(fig);
  }

  function init() {
    document.querySelectorAll("figure.anim:not(.anim-ready)").forEach(setup);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
