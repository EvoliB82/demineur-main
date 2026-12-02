"""
Ici je me charge de gérer la partie du jeu, je définis les règles et les conditions de victoire. J'y cree une troisieme classe Game qui s'appelle avec la difficulté easy medium ou hard, les trois difficultés du jeu.
""" 
from .board import Board

class Game():
    def __init__(self, difficulty : str) -> None:
        """
        Starts the game
        """
        if difficulty == "easy":
            self.board = Board(10,10,10) # 10x10 10 mines
        elif difficulty == "medium":
            self.board = Board(15,15,20) # 15x15 20 mines
        elif difficulty == "hard":
            self.board = Board(40, 15, 40) # 40 x 15 40 mines
        else:
             raise ValueError("Difficulty not defined")
        self.game_over = False # Partie en cours 
        self.won = False # Pas encore gagné
        self.difficulty = difficulty
        self.board.place_mines() # J'appelle la méthode de la classe Board qui pose les mines aléatoirement.
        self.board.calculate_all_neighbors() # Pareil mais je calcule le nombre de mines voisines de chaque cellule
        self.flag_count = 0 # Aucun drapeaux placés
    
    def reveal_area(self, row : int, col : int) -> None:
        """
        Reveals all the neighbor mines that doesn't have any mines
        """
        current = self.board.grid[row][col] # Je récupère les propriétés de la cellule.
        if current.is_revealed or current.is_flagged: # Je vérifie que je n'essaie pas de révéler une cellule révélée ou "flaggée" 
            return None
        current.reveal() # Sinon je la révèle 
        if current.neighbor_mines == 0: # Je vais révéler toutes les cellules non minées environnantes.
            neighbors, cells = self.board.get_neighbors(row, col)
            for cell, (r,c) in zip(neighbors, cells): # J'appelle get_neighbors de chaque cellule voisine
                if self.board.is_possible(r,c): # Si la cellule est sur le plateau
                    self.reveal_area(r,c) # Je révèle les cellules autour de cette cellule. 
# Et ainsi de suite jusqu'à ce que toutes les cellules ainsi révélables soient révélées
    
    def victory(self) -> None:
        """
        Checks if the player won revealing all the non-mine cells
        """
        ok = 0 # Nombre de cellules révélées
        maxi = (self.board.width* self.board.height) - self.board.mine_count # Nombre de cellules révélables
        for i in range(self.board.height):
            for j in range(self.board.width):
                if not (self.board.grid[i][j].is_mine) and self.board.grid[i][j].is_revealed: 
                    ok += 1 # Je balaie le plateau et compte le nombre de cases révélées
        if ok == maxi: Le joueur gagne si toutes les cellules non minées sont révélées
            self.won = True
            self.game_over = True
            self.finish()

    def flag_victory(self) -> None:
        """
        Checks if the player won placing flags on all the mine cells
        """
        flag_coor = [] # Coordonées des drapeaux
        mine_coor = [] # Coordonnées des mines
        for i in range(self.board.height):
            for j in range(self.board.width):
                if self.board.grid[i][j].is_flagged:
                    flag_coor.append((i, j)) # J'actualise les coordonnées des drapeaux.
                if self.board.grid[i][j].is_mine:
                    mine_coor.append((i, j)) # J'actualise les coordonnées des mines.
        if len(flag_coor) == self.board.mine_count: # Tout les drapeaux doivent être placés
            mine_coor_bis = mine_coor.copy() # Je copie la liste
            for i in flag_coor:
                for j in mine_coor_bis:
                    if i == j:
                        mine_coor_bis.remove(j) # Je retire les coordonnées communes aux deux listes
            if len(mine_coor_bis) == 0: Si les deux listes contenanient les mêmes coordonnées le joueur gagne.
                self.game_over = True
                self.won = True
                self.finish()


    def reveal(self, row : int, col : int) -> None:
        """
        Handles the reveal of a cell
        """
        if not (self.game_over) and self.board.is_possible(row, col):
            current = self.board.grid[row][col]
            if not(current.is_revealed or current.is_flagged):
                if current.is_mine: # Si le joueur révèle une mine il perd
                    current.reveal()
                    self.game_over = True
                    self.won = False
                    self.finish()
                else: # Sinon on révèle toutes les cases
                    self.reveal_area(row,col)
                    self.victory() # Et on vérifie si le joueur n'a pas gagné

    
    def toggle_flag(self, row : int, col : int) -> None:
        """
        toggles the flag on the cell
        """
        if self.board.is_possible(row, col):
            current = self.board.grid[row][col]
            if not (self.game_over) and not (current.is_revealed):
                if current.is_flagged: # S'il y avait déjà un drapeau on le retire et on retire 1 au nombre de drapeaux posés
                    current.toggle_flag()
                    self.flag_count -= 1
                else: # Sinon on vérifie qu'il y ait moins de drapeaux que de mines et on pose le drapeau dans ce cas
                    if self.flag_count < self.board.mine_count:
                        current.toggle_flag()
                        self.flag_count += 1 # On incrémente le nombre de drapeaux.
                        self.flag_victory() # On teste si on a déclenché une victoire




    def reveal_all(self) -> None:
        """
        Reveals all the cells
        """
        for i in range(self.board.height):
            for j in range(self.board.width):
                if not (self.board.grid[i][j].is_revealed):
                    self.board.grid[i][j].reveal() # Je révèle toutes les cellules en fin de partie.

    def finish(self) -> None:
        """
        Clears the board when the game is finsihed
        """
        if self.game_over:
            self.reveal_all() # Si on déclenche la fin de la partie on révèle toutes les cellules

                


