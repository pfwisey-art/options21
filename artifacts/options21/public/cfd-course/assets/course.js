(function () {
  "use strict";

  // Interactive Quiz Engine
  window.initOptions21Quiz = function (containerId, questions) {
    var root = document.getElementById(containerId);
    if (!root || !Array.isArray(questions)) return;

    var state = { answered: {}, correct: 0 };

    var scoreBar = document.createElement("div");
    scoreBar.className = "quiz-scorebar";
    scoreBar.innerHTML =
      '<div><strong>Progress:</strong> <span data-q-done>0</span> / ' + questions.length +
      ' &middot; <strong>Score:</strong> <span data-q-score>0</span> / ' + questions.length +
      ' (<span data-q-pct>0%</span>)</div>' +
      '<div style="display:flex;gap:8px">' +
      '<button type="button" class="btn" data-q-reset>Reset Quiz</button>' +
      '</div>';
    root.appendChild(scoreBar);

    var list = document.createElement("div");
    root.appendChild(list);

    function updateScore() {
      var done = Object.keys(state.answered).length;
      var pct = questions.length ? Math.round((state.correct / questions.length) * 100) : 0;
      scoreBar.querySelector("[data-q-done]").textContent = String(done);
      scoreBar.querySelector("[data-q-score]").textContent = String(state.correct);
      scoreBar.querySelector("[data-q-pct]").textContent = pct + "%";
    }

    function render() {
      list.innerHTML = "";
      state = { answered: {}, correct: 0 };
      updateScore();

      questions.forEach(function (q, idx) {
        var card = document.createElement("div");
        card.className = "quiz-item";

        var qEl = document.createElement("div");
        qEl.className = "quiz-q";
        qEl.textContent = "Q" + (idx + 1) + ". " + q.q;
        card.appendChild(qEl);

        var optsEl = document.createElement("div");
        optsEl.className = "quiz-opts";

        var fbEl = document.createElement("div");
        fbEl.className = "quiz-feedback";

        q.options.forEach(function (optText, optIdx) {
          var btn = document.createElement("button");
          btn.type = "button";
          btn.className = "quiz-opt";
          btn.style.textAlign = "left";
          btn.style.color = "var(--text)";
          btn.innerHTML =
            '<span style="font-family:var(--mono);color:var(--gold-bright);font-weight:600">' +
            String.fromCharCode(65 + optIdx) + '.</span> <span>' + optText + '</span>';

          btn.addEventListener("click", function () {
            if (state.answered[idx] !== undefined) return;
            state.answered[idx] = optIdx;
            var allBtns = optsEl.querySelectorAll(".quiz-opt");
            allBtns.forEach(function (b, bIdx) {
              b.disabled = true;
              if (bIdx === q.answer) b.classList.add("correct");
            });
            if (optIdx === q.answer) {
              state.correct += 1;
              fbEl.innerHTML = '<strong style="color:var(--green)">Correct.</strong> ' + q.rationale;
            } else {
              btn.classList.add("wrong");
              fbEl.innerHTML = '<strong style="color:var(--red)">Not quite.</strong> ' + q.rationale;
            }
            fbEl.style.display = "block";
            updateScore();
          });
          optsEl.appendChild(btn);
        });

        card.appendChild(optsEl);
        card.appendChild(fbEl);
        list.appendChild(card);
      });
    }

    scoreBar.querySelector("[data-q-reset]").addEventListener("click", render);
    render();
  };
})();
