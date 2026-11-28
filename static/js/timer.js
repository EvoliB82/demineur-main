let seconds = 0;
let minutes = 0;
let timer = null;

export function startTimer(time) {
  if (timer !== null) return;  
  
  timer = setInterval(() => {
        seconds++;
        minutes = Math.floor(seconds/60);
        const s = seconds % 60;
        time.textContent = `Time ${minutes} : ${String(s).padStart(2, "0")}`;
    }, 1000);
}

export function resetTimer(time) {
  clearInterval(timer);
  timer = null;
  seconds = 0;
  time.textContent = "Time 0 : 00";
}

export function stopTimer() {
    clearInterval(timer);
}