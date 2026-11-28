from .board import Board

class Game():
    def __init__(self, difficulty : str) -> None:
        """
        Starts the game
        """
        if difficulty == "easy":
            self.board = Board(10,10,10)
        elif difficulty == "medium":
            self.board = Board(15,15,20)
        elif difficulty == "hard":
            self.board = Board(40, 15, 40)
        else:
             raise ValueError("Difficulty not defined")
        self.game_over = False
        self.won = False
        self.difficulty = difficulty
        self.board.place_mines()
        self.board.calculate_all_neighbors()
        self.flag_count = 0
    
    def reveal_area(self, row : int, col : int) -> None:
        """
        Reveals all the neighbor mines that doesn't have any mines
        """
        current = self.board.grid[row][col]
        if current.is_revealed or current.is_flagged:
            return None
        current.reveal()
        if current.neighbor_mines == 0:
            neighbors, cells = self.board.get_neighbors(row, col)
            for cell, (r,c) in zip(neighbors, cells):
                if self.board.is_possible(r,c):
                    self.reveal_area(r,c)
    
    def victory(self) -> None:
        """
        Checks if the player won revealing all the non-mine cells
        """
        ok = 0
        maxi = (self.board.width* self.board.height) - self.board.mine_count
        for i in range(self.board.height):
            for j in range(self.board.width):
                if not (self.board.grid[i][j].is_mine) and self.board.grid[i][j].is_revealed:
                    ok += 1
        if ok == maxi:
            self.won = True
            self.game_over = True
            self.finish()

    def flag_victory(self) -> None:
        """
        Checks if the player won placing flags on all the mine cells
        """
        flag_coor = []
        mine_coor = []
        for i in range(self.board.height):
            for j in range(self.board.width):
                if self.board.grid[i][j].is_flagged:
                    flag_coor.append((i, j))
                if self.board.grid[i][j].is_mine:
                    mine_coor.append((i, j))
        if len(flag_coor) == self.board.mine_count:
            mine_coor_bis = mine_coor.copy()
            for i in flag_coor:
                for j in mine_coor_bis:
                    if i == j:
                        mine_coor_bis.remove(j)
            if len(mine_coor_bis) == 0:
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
                if current.is_mine:
                    current.reveal()
                    self.game_over = True
                    self.won = False
                    self.finish()
                else:
                    self.reveal_area(row,col)
                    self.victory()

    
    def toggle_flag(self, row : int, col : int) -> None:
        """
        toggles the flag on the cell
        """
        if self.board.is_possible(row, col):
            current = self.board.grid[row][col]
            if not (self.game_over) and not (current.is_revealed):
                if current.is_flagged:
                    current.toggle_flag()
                    self.flag_count -= 1
                else:
                    if self.flag_count < self.board.mine_count:
                        current.toggle_flag()
                        self.flag_count += 1
                        self.flag_victory()




    def reveal_all(self) -> None:
        """
        Reveals all the cells
        """
        for i in range(self.board.height):
            for j in range(self.board.width):
                if not (self.board.grid[i][j].is_revealed):
                    self.board.grid[i][j].reveal()

    def finish(self) -> None:
        """
        Clears the board when the game is finsihed
        """
        if self.game_over:
            self.reveal_all()

                


