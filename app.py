from flask import Flask
from game.game import Game
from routes.game_routes import game_bp

app = Flask(__name__)
game = Game("easy")
app.config["GAME"] = game

app.register_blueprint(game_bp)


if __name__ == "__main__":
    app.run(debug=True)

