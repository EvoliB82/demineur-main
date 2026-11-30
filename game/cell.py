"""
Ici pour faire mon démineur j'emploie des classes. C'est à dire que je définis un nouveau type comme int ou float, que j'appelle Cell. Une cell (donc une cellule du plateau) est definie selon qu'elle est ou non minée. 
"""
class Cell(): 
    def __init__(self, is_mine : bool = False) -> None:
        """
        Initializes the cell
        """
        self.is_mine = is_mine # Ici la cellule contient une mine si on cree l'objet Cell(True) et est safe si on cree Cell(False).
        self.is_revealed = False # Toujours masquée lorque créée.
        self.is_flagged = False # Jamais deja "flaggée" lorsque créée.
        self.neighbor_mines = 0 # Ce nombre sera calculé dans board.py et sert au moteur de jeu à connaître le nombre de cellules voisines à la case contenant des mines. 

    def reveal(self) -> None:
        """
        Reaveals the cell
        """
        if not self.is_flagged:
            self.is_revealed = True # On révèle simplement la cellule

    def toggle_flag(self) -> None:
        """
        Toggles a flag on a non revealed cell
        """
        if not self.is_revealed: # On n'a pas le droit de "flagger" une case déjà révélée
            self.is_flagged = not self.is_flagged # On inverse le fait que la case contienne un drapeau ou non

