import {getBoardInfo, getBoard, revealCell, toggleFlag, testVictory} from "./api.js";


export function generateBoard(width, height, board, victory, mine, startTimerIfNeeded, checkVictory) {
  board.replaceChildren();
  board.style.display = "grid";
  let cellSize = width === 10 ? "40px" : width === 15 ? "30px" : "22px";
  board.style.gridTemplateColumns = `repeat(${width}, ${cellSize})`;
  board.style.width = "min(100%, 900px)";
  victory.textContent = "In Game";
  getBoardInfo().then(data => {
      mine.textContent = `${data.mine_count} mines on the board`;

      const flagsRemaining = document.getElementById("flags-remaining");
      flagsRemaining.textContent = `Flags: ${data.mine_count}`;
  });
  for (let i = 0; i < height; i++) {
    for (let j = 0; j < width; j++) {
      const cell = document.createElement("button");
      cell.className = "cell";
      cell.id = `cell-${i}-${j}`;
      board.appendChild(cell);
      cell.addEventListener("click", () => {
    startTimerIfNeeded();
    revealCell(i, j).then(response => {
          updateBoard(board);
          checkVictory(victory);
        });
      });
      cell.addEventListener("contextmenu", (event) => {
          event.preventDefault();


    toggleFlag(i, j).then(response => {
            updateBoard(board);
            checkVictory(victory);
          });
      });
    }
  }
} 


export function updateBoard(board) {
    Promise.all([getBoard(), testVictory(), getBoardInfo()])
    .then(([data, game, info]) => {
        const gameOver = game.GO;
        let flagsPlaced = 0;

        for (let i = 0; i < data.length; i++) {
            for (let j = 0; j < data[i].length; j++) {
                const cell = board.children[i * data[i].length + j];
                const cellData = data[i][j];

                if (cellData.flagged) {
                    flagsPlaced++;
                }

                if (gameOver && cellData.flagged) {
                    if (cellData.is_mine) {
                        cell.textContent = "✓";
                        cell.className = "cell revealed flag-correct";
                    } else {
                        cell.textContent = "✕";
                        cell.className = "cell revealed flag-wrong";
                    }
                }

                else if (cellData.revealed) {
                    if (cellData.is_mine) {
                        cell.textContent = "💣";
                        cell.className = "cell revealed mine";
                    } else {
                        const number = cellData.neighbor_mines;
                        cell.textContent = number || "";
                        cell.className = "cell revealed";

                        if (number > 0) {
                            cell.classList.add(`number-${number}`);
                        }
                    }
                }

                else {
                    cell.className = "cell";

                    if (cellData.flagged) {
                        cell.textContent = "🚩";
                    } else {
                        cell.textContent = "";
                    }
                }

                if (cellData.revealed || gameOver) {
                    cell.disabled = true;
                } else {
                    cell.disabled = false;
                }
            }
        }

        const flagsRemaining = document.getElementById("flags-remaining");
        flagsRemaining.textContent = `Flags: ${info.mine_count - flagsPlaced}`;
    });
}
