from .cell import Cell
from random import randint
class Board:
    def __init__(self, width : int, height : int, mine_count : int = 0) -> None:
        """
        Initializes the board
        """
        self.width = width
        self.height = height
        self.mine_count = mine_count
        self.grid = [[Cell() for _ in range(self.width)] for _ in range(self.height)]

    def place_mines(self):
        mines_coor = []
        for _ in range(self.mine_count):
            j,i = randint(0, self.width - 1), randint(0, self.height - 1)
            coordinates = (i,j)
            while coordinates in mines_coor:
                j,i = randint(0, self.width - 1), randint(0, self.height - 1)
                coordinates = (i,j)
            mines_coor.append(coordinates)
            self.grid[i][j].is_mine = True


   

    def get_neighbors(self, row : int, col : int) -> tuple[list[Cell], list[tuple[int, int]]]:
        """
        Gets the surrounding cells
        """
        neighbors = []
        cells = []
        if not ((0 <= row < self.height) and (0 <= col < self.width)):
            raise ValueError("row or column out of range") 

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
                neighbors.append(self.grid[row + i][col + j])
                cells.append((row + i, col + j))
        return neighbors, cells




    def calculate_neighbors(self, row : int, col : int) -> None:
        """
        Calculates the number of mines surrounding
        """  
        count = 0
        neighbors, _ = self.get_neighbors(row,col)
        for i in neighbors:
           if i.is_mine:
                count += 1
        current = self.grid[row][col]
        current.neighbor_mines = count
    
    def calculate_all_neighbors(self)-> None:
        """
        Calculates the number of neighbors mine of each cell
        """
        for i in range(self.height):
            for j in range(self.width):
                self.calculate_neighbors(i,j)

    def is_possible(self, row : int, col : int) -> bool:
        """
        Returns if the cell belongs to the board
        """
        return (0 <= row < self.height) and (0 <= col < self.width)
b = Board(10, 10, 5)
b.get_neighbors(5,5)