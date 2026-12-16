/* 매일 1문제 — 화면 동작 (수식 · 보기 퀴즈 · 정답 토글 · 진행 바 · 코드 복사 · 아카이브 검색) */
(function () {
  "use strict";

  /* --- 수식 ------------------------------------------------------------- */
  function renderMath() {
    if (typeof window.renderMathInElement !== "function") return;
    try {
      window.renderMathInElement(document.body, {
        delimiters: [
          { left: "\\[", right: "\\]", display: true },
          { left: "$$", right: "$$", display: true },
          { left: "\\(", right: "\\)", display: false },
          { left: "$", right: "$", display: false }
        ],
        ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code", "option"],
        ignoredClasses: ["code", "fig", "katex"],
        throwOnError: false,
        errorColor: "#fc6255"
      });
    } catch (err) {
      /* 수식 렌더가 실패해도 본문은 그대로 읽힌다. */
    }
  }

  /* --- 정답 토글 -------------------------------------------------------- */
  function setReveal(box, open) {
    var btn = box.querySelector(".reveal-btn");
    var body = box.querySelector(".reveal-body");
    if (!body) return;
    box.setAttribute("data-open", open ? "true" : "false");
    body.hidden = !open;
    if (btn) btn.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) renderMath();
  }

  function openReveal(box) {
    var body = box.querySelector(".reveal-body");
    if (!body || !body.hidden) return;
    setReveal(box, true);
  }

  function initReveals() {
    document.querySelectorAll(".reveal").forEach(function (box) {
      var btn = box.querySelector(".reveal-btn");
      if (!btn || !box.querySelector(".reveal-body")) return;
      btn.addEventListener("click", function () {
        var open = box.getAttribute("data-open") === "true";
        setReveal(box, !open);
      });
    });
  }

  /* --- 보기 클릭 정답 확인 ------------------------------------------------ */
  function prefersReducedMotion() {
    return window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  }

  function initQuizzes() {
    document.querySelectorAll("[data-quiz]").forEach(function (quiz) {
      var answer = parseInt(quiz.getAttribute("data-answer"), 10);
      var buttons = Array.prototype.slice.call(quiz.querySelectorAll(".choice"));
      var feedback = quiz.querySelector(".quiz-feedback");
      var msg = quiz.querySelector(".quiz-msg-text");
      var sub = quiz.querySelector(".quiz-sub");
      var jump = quiz.querySelector(".quiz-jump");
      if (!answer || !buttons.length || !feedback || !msg) return;

      var solved = false;

      function show(kind) {
        feedback.hidden = false;
        feedback.classList.toggle("is-correct", kind === "correct");
        feedback.classList.toggle("is-wrong", kind === "wrong");
        if (kind === "correct") {
          msg.textContent = "정답입니다!";
          if (sub) sub.textContent = "이 보기가 바로 정답입니다.";
        } else {
          msg.textContent = "오답입니다.";
          if (sub) sub.textContent = "다시 골라보거나 아래 해설을 확인해 보세요.";
        }
      }

      buttons.forEach(function (btn) {
        btn.addEventListener("click", function () {
          if (solved) return;
          quiz.classList.add("is-touched");
          var picked = parseInt(btn.getAttribute("data-choice"), 10);
          if (picked === answer) {
            solved = true;
            btn.classList.add("is-correct");
            btn.setAttribute("aria-pressed", "true");
            quiz.classList.add("is-solved");
            quiz.setAttribute("data-solved", "true");
            show("correct");
          } else {
            btn.classList.add("is-wrong");
            btn.setAttribute("aria-pressed", "false");
            show("wrong");
          }
        });
      });

      /* 오답 뒤 바로 해설로: 연습문제는 접혀 있는 정답·풀이까지 펼쳐 준다. */
      if (jump && quiz.getAttribute("data-jump") === "reveal") {
        jump.addEventListener("click", function (event) {
          var section = quiz.closest("section");
          var reveal = section && section.querySelector(".reveal");
          if (!reveal) return;
          event.preventDefault();
          openReveal(reveal);
          reveal.scrollIntoView({
            behavior: prefersReducedMotion() ? "auto" : "smooth",
            block: "start"
          });
          var target = reveal.querySelector(".reveal-btn");
          if (target) target.focus({ preventScroll: true });
        });
      }
    });
  }

  /* --- 코드 복사 -------------------------------------------------------- */
  function initCopy() {
    document.querySelectorAll("[data-copy]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var box = btn.closest(".code");
        var code = box && box.querySelector("code");
        if (!code) return;
        var text = code.innerText;
        var done = function () {
          var old = btn.textContent;
          btn.textContent = "복사됨";
          setTimeout(function () { btn.textContent = old; }, 1400);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(done, function () {});
        } else {
          var ta = document.createElement("textarea");
          ta.value = text;
          document.body.appendChild(ta);
          ta.select();
          try { document.execCommand("copy"); done(); } catch (e) {}
          document.body.removeChild(ta);
        }
      });
    });
  }

  /* --- 읽기 진행 바 ------------------------------------------------------ */
  function initProgress() {
    var bar = document.querySelector(".progress");
    var article = document.querySelector(".post-body");
    if (!bar || !article) return;
    var raf = 0;
    function update() {
      raf = 0;
      var rect = article.getBoundingClientRect();
      var start = article.offsetTop;
      var total = article.offsetHeight - window.innerHeight * 0.45;
      var scrolled = window.scrollY - start + window.innerHeight * 0.3;
      var pct = total > 0 ? Math.min(1, Math.max(0, scrolled / total)) : 0;
      bar.style.width = (pct * 100).toFixed(2) + "%";
    }
    function onScroll() {
      if (!raf) raf = window.requestAnimationFrame(update);
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    update();
  }

  /* --- 아카이브 검색 ----------------------------------------------------- */
  function initFilter() {
    var input = document.querySelector("[data-filter]");
    var root = document.querySelector("[data-archive]");
    if (!input || !root) return;
    var items = Array.prototype.slice.call(root.querySelectorAll(".archive-list li"));
    var groups = Array.prototype.slice.call(root.querySelectorAll(".archive-group"));
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      items.forEach(function (li) {
        var hit = !q || li.textContent.toLowerCase().indexOf(q) !== -1;
        li.style.display = hit ? "" : "none";
      });
      groups.forEach(function (g) {
        var visible = g.querySelectorAll(".archive-list li:not([style*='display: none'])").length;
        g.style.display = visible ? "" : "none";
      });
    });
  }

  /* --- 도해 등장 애니메이션 ---------------------------------------------- */
  function initFigReveal() {
    var figs = document.querySelectorAll(".fig svg");
    if (!figs.length || !("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.25 });
    figs.forEach(function (svg) { io.observe(svg); });
  }

  function boot() {
    initReveals();
    initQuizzes();
    initCopy();
    initProgress();
    initFilter();
    initFigReveal();
    renderMath();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
