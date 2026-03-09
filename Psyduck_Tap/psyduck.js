let score = 0;
let stress = 0;
let stressIncrease;
let gameOver = false;

const scoreEl = document.getElementById("score");
const stressFill = document.getElementById("stress-fill");
const psyduck = document.getElementById("psyduck");
const gameOverEl = document.getElementById("game-over");

function increaseStress() {
  if (gameOver) return;

  stress += 1;
  if (stress >= 100) {
    endGame();
  } else {
    stressFill.style.width = stress + "%";
  }
}

function tapPsyduck() {
  if (gameOver) return;

  score += 1;
  stress = Math.max(0, stress - 10); // reduce stress
  stressFill.style.width = stress + "%";
  scoreEl.textContent = "Score: " + score;
}

function endGame() {
  gameOver = true;
  clearInterval(stressIncrease);
  gameOverEl.classList.remove("hidden");
  psyduck.src = "Psyduck_Exploded.png"
}

function restartGame() {
  score = 0;
  stress = 0;
  gameOver = false;
  scoreEl.textContent = "Score: 0";
  stressFill.style.width = "0%";
  gameOverEl.classList.add("hidden");
  stressIncrease = setInterval(increaseStress, 50);
  psyduck.src = "Psyduck.png";
}
psyduck.addEventListener("click", tapPsyduck);
window.onload = restartGame;
 