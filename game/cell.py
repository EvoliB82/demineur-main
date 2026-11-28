class Cell():
    def __init__(self, is_mine : bool = False) -> None:
        """
        Initializes the cell
        """
        self.is_mine = is_mine
        self.is_revealed = False
        self.is_flagged = False
        self.neighbor_mines = 0

    def reveal(self) -> None:
        """
        Reaveals the cell
        """
        if not self.is_flagged:
            self.is_revealed = True

    def toggle_flag(self) -> None:
        """
        Toggles a flag on a non revealed cell
        """
        if not self.is_revealed:
            self.is_flagged = not self.is_flagged

