import {newGameRequest, testVictory} from "./api.js";
import {generateBoard} from "./board.js";
import {stopTimer} from "./timer.js"

let hasCelebrated = false;

export function newGame(difficulty, board, victory, mine, startTimerIfNeeded, checkVictory) {
    hasCelebrated = false;

    newGameRequest(difficulty).then(data => {
        generateBoard(data.width, data.height, board, victory, mine, startTimerIfNeeded, checkVictory);
    });
}
export function checkVictory(victory) {
  testVictory().then(data => {
      if (data.GO === true) {
      if (data.victory === true) {
          stopTimer();
          victory.textContent = "Victory !";

          if (!hasCelebrated) {
              launchFireworks();
              hasCelebrated = true;
          }
      }
        else {
          victory.textContent = "Defeat !"
          stopTimer();
        }
      }
      else {
        victory.textContent = "In Game";
      }
    });
  }


  function launchFireworks() {
    const container = document.createElement("div");
    container.className = "fireworks";

    const colors = ["#F43F5E", "#38BDF8", "#A78BFA", "#22C55E", "#FACC15"];

    for (let burst = 0; burst < 3; burst++) {
        const x = 20 + Math.random() * 60;
        const y = 20 + Math.random() * 40;

        for (let i = 0; i < 25; i++) {
            const particle = document.createElement("span");
            particle.className = "firework-particle";

            const angle = Math.random() * Math.PI * 2;
            const distance = 60 + Math.random() * 100;

            particle.style.left = `${x}%`;
            particle.style.top = `${y}%`;
            particle.style.setProperty("--dx", `${Math.cos(angle) * distance}px`);
            particle.style.setProperty("--dy", `${Math.sin(angle) * distance}px`);
            particle.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];

            container.appendChild(particle);
        }
    }

    document.body.appendChild(container);

    setTimeout(() => {
        container.remove();
    }, 1500);
}