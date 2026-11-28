console.log("GAME.JS CHARGÉ");

const board = document.getElementById("board");
const easy = document.getElementById("easy");
const medium = document.getElementById("medium");
const hard = document.getElementById("hard");
const victory = document.getElementById("victory")
const mine = document.getElementById("mine_count");
const time = document.getElementById("time");
let seconds = 0;
let minutes = 0;
let timer = null;

function startTimer() {
  if (timer !== null) return;  
  
  timer = setInterval(() => {
        seconds++;
        minutes = Math.floor(seconds/60);
        s = seconds % 60
        time.textContent = `Time ${minutes} : ${String(s).padStart(2, "0")}`;
    }, 1000);
}

function generateBoard(width, height) {
  board.replaceChildren();
  board.style.display = "grid";
  board.style.gridTemplateColumns = `repeat(${width}, 2rem)`;
  victory.textContent = "In Game";
  clearInterval(timer);
  timer = null;
  seconds = 0;
  minutes = 0;
  fetch("/board-info")
  .then(response => response.json())
  .then(data => {
    mine.textContent = `${data.mine_count} mines on the board`;
  }
  );
  for (let i = 0; i < height; i++) {
    for (let j = 0; j < width; j++) {
      const cell = document.createElement("button");
      cell.className = "cell";
      cell.id = `cell-${i}-${j}`;
      board.appendChild(cell);
      cell.addEventListener("click", () => {

        
        if (timer === null) {
          startTimer();
        }
        fetch("/reveal", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ row: i, col: j }),
        }).then(response => {
          updateBoard();
        });
      });
      cell.addEventListener("contextmenu", (event) => {
          event.preventDefault();


          fetch("/toggle-flag", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ row: i, col: j }),
          }).then(response => {
            updateBoard();
          });
      });
    }
  }
} 

function updateBoard() {
  fetch("/test")
    .then(response => response.json())
    .then(data => {
      for (let i = 0; i < data.length; i++) {
        for (let j = 0; j < data[i].length; j++) {
          const cell = document.getElementById(`cell-${i}-${j}`);
          const cellData = data[i][j];
          if (cellData.revealed) {
            if (cellData.is_mine) {
              cell.textContent = "💣";
              cell.className = "cell revealed mine";
            } else {
              cell.textContent = cellData.neighbor_mines || "";
              cell.className = "cell revealed";
            }
            cell.disabled = true;
          } else {
            if (cellData.flagged){
              cell.textContent = "🚩"
            }
            else{
              cell.textContent = ""; 
            }
          }
        }
      }
    });
    get_victory();
}

function newGame(difficulty) {
    fetch("/new-game", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ difficulty })
    }).then(response => response.json())
    .then(data => generateBoard(data.width, data.height));

}

fetch("/board-info")
  .then(response => response.json())
  .then(data => {
    generateBoard(data.width, data.height);
  }
  );

function get_victory() {
  fetch("/test-victory")
    .then(response => response.json())
    .then(data => {
      if (data.GO === true) {
        if (data.victory === true){
        clearInterval(timer);
        victory.textContent = "Victory !";
        }
        else {
          victory.textContent = "Defeat !"
          clearInterval(timer);
        }
      }
      else {
        victory.textContent = "In Game";
      }
    });
  }


easy.addEventListener("click", () => newGame("easy"));
medium.addEventListener("click", () => newGame("medium"));
hard.addEventListener("click", () => newGame("hard"));