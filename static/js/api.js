export function getBoardInfo() {
    return fetch("/board-info")
      .then(response => response.json());
}

export function getBoard() {
    return fetch("/test")
    .then(response => response.json());
}

export function revealCell(row, col) {
    return fetch("/reveal", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ row: row, col: col }),
    }).then(response => response.json());
}


export function toggleFlag(row, col) {
    return fetch("/toggle-flag", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ row: row, col: col }),
              }).then(response => response.json());
}

export function newGameRequest(difficulty) {
    return fetch("/new-game", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
            body: JSON.stringify({ difficulty })
            }).then(response => response.json());
}

export function testVictory() {
    return fetch("/test-victory")
        .then(response => response.json());
}