"""
Ici dans board.py, je crée a nouveau une classe, la classe Board. Cet objet gère uniquement le plateau, c'est a dire qu'il contient les cases et leurs valeurs. On l'appelle ainsi : Board(w,h,m_c). w correspond à la largeur du plateau, soit le nombre de colonnes. h correspond à la hauteur du plateau, c'est à dire au nombre de colonnes di plateau. Enfin m_c correspond au nombre de mines présentes sur le plateau. 
"""
from .cell import Cell # Ici on va simplement utiliser la classe Cell() pour creer nos cases en fonction du nombre demandé et le nombre de mines. 
from random import randint # Pour plasser améatoirement les mines sur les cases
class Board:
    def __init__(self, width : int, height : int, mine_count : int = 0) -> None:
        """
        Initializes the board
        """
        self.width = width # On definit la largeur pour qu'elle soit utilisable dans tout le code.
        self.height = height # Idem pour la hauteur.
        self.mine_count = mine_count # Et pour le nombre de mines
        self.grid = [[Cell() for _ in range(self.width)] for _ in range(self.height)] # On creer un tableau 2D de listes. Il a la largeur du plateau et sa hauteur. (il y a donc hauteur liste de largeur éléments). Chaque element est une cellule qui n'est pas minée.

    def place_mines(self):
        mines_coor = [] # On stocke les coordonées des mines.
        for _ in range(self.mine_count):
            j,i = randint(0, self.width - 1), randint(0, self.height - 1)
            coordinates = (i,j) # On prend des corrdonnees aléatoires.
            while coordinates in mines_coor: # Si elle est deja minée on la rechoisit aléatoirement
                j,i = randint(0, self.width - 1), randint(0, self.height - 1)
                coordinates = (i,j)
            mines_coor.append(coordinates)
            self.grid[i][j].is_mine = True # On mine la case


   

    def get_neighbors(self, row : int, col : int) -> tuple[list[Cell], list[tuple[int, int]]]:
        """
        Gets the surrounding cells
        """
        neighbors = [] # Contient les objets Cell et ses méthodes + ses attributs des cellules voisines
        cells = [] # Contient les coordonées des cellules voisines.
        if not ((0 <= row < self.height) and (0 <= col < self.width)):
            raise ValueError("row or column out of range") 
"""
La ligne d'au dessus vérifie que la case appartienne au plateau.
les lignes qui suivent definissent comment parcourir le tableau à partir des coordonnées de la cellule. La cellule n'a pas autant de voisine si elle est dans un coin, sur le bord ou au milieu du plateau.
exemple : 
0 0 0 1 1
1 c 0 1 1
1 1 0 0 0 
c est la cellule dont on cherche les coordonées. On commence par la colonne précedente donc coordonées (-1,x) par rapport à la cellule, puis on parcourt la ligne du dessus donc (-1,-1) et apres (-1,0)... au final on parcourt les tuple deltar et deltac qui sont deux tuple qui calculent automatiquement quelles sont les coordonnées des cellules voisines par rapport a la cellule de coordonnées (row, col).
"""
        if row == 0:
            deltar = (0,1)
        elif row == self.height - 1:
            deltar = (-1,0)
        else:
            deltar = (-1,0,1)
        if col == 0: 
            deltac = (0,1)
        elif col == self.width -1:
            deltac = (-1,0)
        else : 
            deltac = (-1,0,1)
        for i in deltar:
            current = False
            if i == 0:
                current = True
            for j in deltac:
                if current and j == 0:
                    continue
                neighbors.append(self.grid[row + i][col + j]) # On rajoute les éléments Cell
                cells.append((row + i, col + j)) # On rajoute les coordonées
        return neighbors, cells




    def calculate_neighbors(self, row : int, col : int) -> None:
        """
        Calculates the number of mines surrounding
        """  
        count = 0
        neighbors, _ = self.get_neighbors(row,col) # get_neighbors() renvoie deux listes je n'ai besoin que de la première pour savoir si c'est une mine, j'appelle donc la deuxième _
        for i in neighbors:
           if i.is_mine:
                count += 1 # Je rajoute une mine voisine si la cellule voisine que j'étudie possède une mine.
        current = self.grid[row][col] # J'accède à l'objet Cell pour pouvoir le modifier
        current.neighbor_mines = count # C'est ici que j'actualise le 0 a priori immutable de la classe Cell.
    
    def calculate_all_neighbors(self)-> None:
        """
        Calculates the number of neighbors mine of each cell
        """
        for i in range(self.height):
            for j in range(self.width):
                self.calculate_neighbors(i,j) # Pour chaque cellule je calcule le nombre de mines voisines.

    def is_possible(self, row : int, col : int) -> bool:
        """
        Returns if the cell belongs to the board
        """
        return (0 <= row < self.height) and (0 <= col < self.width) # Calcule si la cellule appartient au plateau. Utile pour d'autres modules.
