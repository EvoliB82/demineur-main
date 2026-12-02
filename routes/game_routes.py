"""
Ce module n'utilise pas de classes, mais le module Flask qui permet à Python de créer un serveur local avec lequel l'interface Web communique. C'est grâce à lui que l'on fait le pont entre le backend (logique avec Python) et le frontend (affichage via l'interface Web : HTML, CSS, JS).
"""

from flask import Blueprint, current_app, jsonify, request, render_template
from game.game import Game

game_bp = Blueprint("game", __name__) # Je crée le pont entre Flask et les différentes routes de mon application.

def get_game(): 
    return current_app.config["GAME"] # Je récupère la partie actuellement stockée dans la configuration de mon application Flask.


@game_bp.route("/reveal", methods=["POST"]) # Je crée une route qui permet au frontend de demander la révélation d'une cellule.
def reveal():
    data = request.get_json() # Je récupère les données envoyées par le frontend au format JSON.
    r = data["row"] # Je récupère la ligne de la cellule à révéler.
    c = data["col"] # Je récupère la colonne de la cellule à révéler.

    get_game().reveal(r,c) # J'appelle la méthode reveal de ma classe Game pour gérer la révélation de la cellule.
    return jsonify({"success": True}) # Je renvoie une confirmation au frontend pour lui indiquer que l'opération a été effectuée.


@game_bp.route("/toggle-flag", methods=["POST"]) # Je crée une route qui permet au frontend de demander la pose ou le retrait d'un drapeau.
def flag():
    data = request.get_json() # Je récupère les données envoyées par le frontend au format JSON.
    r = data["row"] # Je récupère la ligne de la cellule concernée.
    c = data["col"] # Je récupère la colonne de la cellule concernée.

    get_game().toggle_flag(r,c) # J'appelle la méthode toggle_flag de ma classe Game pour gérer le drapeau sur la cellule.
    return jsonify({"success": True}) # Je renvoie une confirmation au frontend.


@game_bp.route("/test") # Je crée une route qui me permet de tester et de récupérer l'état actuel de mon plateau.
def test():
    game = get_game() # Je récupère la partie en cours.
    grid = game.board.grid # Je récupère la grille de cellules de mon plateau.
    grid_data = [] # Je crée une liste qui contiendra les informations de chaque ligne du plateau.

    for i in range(game.board.height): # Je parcours toutes les lignes de mon plateau.
        row_data = [] # Je crée une liste qui contiendra les informations des cellules de la ligne actuelle.
        for j in range(game.board.width): # Je parcours toutes les colonnes de mon plateau.
            cell = grid[i][j] # Je récupère la cellule située aux coordonnées actuelles.
            row_data.append({
                "revealed": cell.is_revealed, # Je récupère l'état de révélation de la cellule.
                "flagged": cell.is_flagged, # Je récupère l'état du drapeau de la cellule.
                "neighbor_mines": cell.neighbor_mines if cell.is_revealed else None, # Je récupère le nombre de mines voisines uniquement si la cellule est révélée.
                "is_mine": cell.is_mine if game.game_over else None, # Je récupère la présence éventuelle d'une mine uniquement lorsque la partie est terminée.
            })
        grid_data.append(row_data) # J'ajoute les informations de la ligne actuelle à ma grille de données.

    return jsonify(grid_data) # Je transforme mes données en JSON pour pouvoir les transmettre au frontend.


@game_bp.route("/test-victory") # Je crée une route qui me permet de vérifier l'état de la partie et de tester les conditions de victoire.
def victory():
    data = {
        "victory" : get_game().won, # Je récupère l'information qui indique si le joueur a gagné.
        "GO" : get_game().game_over # Je récupère l'information qui indique si la partie est terminée.
    }
    return jsonify(data) # Je renvoie ces informations au frontend au format JSON.


@game_bp.route("/board-info") # Je crée une route qui permet de récupérer les informations générales du plateau.
def info():
    grid = get_game().board # Je récupère le plateau de la partie en cours.
    data = {
        "width" : grid.width, # Je récupère la largeur du plateau.
        "height" : grid.height, # Je récupère la hauteur du plateau.
        "mine_count" : grid.mine_count # Je récupère le nombre total de mines présentes sur le plateau.
    }
    return jsonify(data) # Je transmets ces informations au frontend au format JSON.


@game_bp.route("/") # Je crée la route principale de mon application, qui correspond à la page d'accueil.
def index():
    return render_template("index.html") # Je demande à Flask d'afficher le fichier HTML de mon interface.


@game_bp.route("/new-game", methods = ["POST"]) # Je crée une route qui permet au frontend de demander le lancement d'une nouvelle partie.
def new_game():
    data_js = request.get_json() # Je récupère les données envoyées par le frontend au format JSON.
    current_app.config["GAME"] = Game(data_js["difficulty"]) # Je crée une nouvelle partie avec la difficulté choisie et je la stocke dans la configuration de Flask.

    grid = get_game().board # Je récupère le plateau de la nouvelle partie.
    data = {
        "height" : grid.height, # Je récupère la hauteur du nouveau plateau.
        "width" : grid.width # Je récupère sa largeur.
    }
    return jsonify(data) # Je renvoie les dimensions du nouveau plateau au frontend pour qu'il puisse l'afficher.