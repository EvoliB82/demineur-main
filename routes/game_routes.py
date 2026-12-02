"""
Ce module n'utilise pas de classes, mais le module Flask qui permet à Python de creer un serveur local avec lequel l'interface Web communique. C'est grace à lui qu l'on fait le pont entre backend (logique avec Python) et frontend (affichage via l'interface Web : HTML, CSS, JS)
"""
from flask import Blueprint, current_app, jsonify, request, render_template
from game.game import Game

game_bp = Blueprint("game", __name__) # Je crée le pont

def get_game(): 
    return current_app.config["GAME"] # Je récupère le jeu depuis app.py, qui gère le démarrage du serveur et les nouvelles parties


@game_bp.route("/hello")
def hello():
    print("Hello")
    return f"Hello difficulty : {get_game().difficulty}"

@game_bp.route("/reveal", methods=["POST"])
def reveal():
    data = request.get_json()
    r = data["row"]
    c = data["col"]
    
    get_game().reveal(r,c)
    return jsonify({"success": True})


@game_bp.route("/toggle-flag", methods=["POST"])
def flag():
    data = request.get_json()
    r = data["row"]
    c = data["col"]
    
    get_game().toggle_flag(r,c)
    return jsonify({"success": True})

@game_bp.route("/test")
def test():
    game = get_game()
    grid = game.board.grid
    grid_data = []
    for i in range(game.board.height):
        row_data = []
        for j in range(game.board.width):
            cell = grid[i][j]
            row_data.append({
                "revealed": cell.is_revealed,
                "flagged": cell.is_flagged,
                "neighbor_mines": cell.neighbor_mines if cell.is_revealed else None,
                "is_mine": cell.is_mine if game.game_over else None,
            })
        grid_data.append(row_data)
    return jsonify(grid_data)


@game_bp.route("/test-victory")
def victory():
    data = {
        "victory" : get_game().won,
        "GO" : get_game().game_over
    }
    return jsonify(data)

@game_bp.route("/board-info")
def info():
    grid = get_game().board
    data = {
        "width" : grid.width,
        "height" : grid.height,
        "mine_count" : grid.mine_count
    }
    return jsonify(data)

@game_bp.route("/")
def index():
    return render_template("index.html")

@game_bp.route("/new-game", methods = ["POST"])
def new_game():
    data_js = request.get_json()
    current_app.config["GAME"] = Game(data_js["difficulty"])
    grid = get_game().board
    data = {
        "height" : grid.height,
        "width" : grid.width
    }
    return jsonify(data)
    

