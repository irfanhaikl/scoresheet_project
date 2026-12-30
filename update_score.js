var home_score = 0;
var away_score = 0;

function updateScoreboard() {
    document.getElementById("home-score").innerHTML = home_score;
    document.getElementById("away-score").innerHTML = away_score;
}

function incrementHomeScore() {
    home_score++;
    updateScoreboard();
}

function decrementHomeScore() {
    if (home_score > 0) {
        home_score--;
        updateScoreboard();
    }
}

function incrementAwayScore() {
    away_score++;
    updateScoreboard();
}

function decrementAwayScore() {
    if (away_score > 0) {
        away_score--;
        updateScoreboard();
    }
}

function resetScores() {
    home_score = 0;
    away_score = 0;
    updateScoreboard();
}

function finaliseScores() {
  if (!confirm('Finalise this score? It cannot be changed afterwards.')) return;
  document.querySelectorAll('#live button').forEach(button => button.disabled = true);
  pauseClock();
  document.getElementById('match-status').textContent = 'Full time';
}

let startedAt = null;   // when the clock last started
let elapsed = 0;        // time played before that, in milliseconds
let timer = null;

function showTime() {
  const total = elapsed + (startedAt ? Date.now() - startedAt : 0);
  const mins = Math.floor(total / 60000);
  const secs = String(Math.floor(total / 1000) % 60).padStart(2, '0');
  document.getElementById('match-status').textContent =
    `${startedAt ? 'Live' : 'Paused'}, ${mins}:${secs}`;
}

function startClock() {
  if (timer) return;   // already running
  startedAt = Date.now();
  timer = setInterval(showTime, 500);
  showTime();
}

function pauseClock() {
  if (!timer) return;
  clearInterval(timer);
  timer = null;
  elapsed += Date.now() - startedAt;
  startedAt = null;
  showTime();
}