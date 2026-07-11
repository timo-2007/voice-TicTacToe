from typing import Optional


class Board:
    """Manages the state of the 3x3 board"""

    SIZE = 3
    EMPTY = " "

    def __init__(self) -> None:
        """Creates empty board"""
        self.reset_board()

    def reset_board(self) -> None:
        """Reset the board"""
        self._cells = [[self.EMPTY] * self.SIZE
                       for _ in range(self.SIZE)]

    def is_cell_empty(self, row: int, col: int) -> bool:
        """Returns true if cell is empty or false if cell is not empty"""
        return self._cells[row][col] == self.EMPTY
    
    def get_symbol(self, row: int, col: int) -> str:
        """Returns the symbol at the given cell"""
        return self._cells[row][col]

    def set_symbol(self, row: int, col: int, symbol: str) -> None:
        """Sets a Symbol at given coordinates"""
        self._cells[row][col] = symbol

    def check_winner(self) -> Optional[str]:
        """Determines a winner (if possible)"""
        lines = []
        for i in range(self.SIZE):
            lines.append(self._cells[i])
            lines.append([self._cells[r][i] for r in range(self.SIZE)])
        lines.append([self._cells[i][i] for i in range(self.SIZE)])
        lines.append([self._cells[i][self.SIZE - 1 - i]
                      for i in range(self.SIZE)])

        for line in lines:
            if line[0] != self.EMPTY and line.count(line[0]) == self.SIZE:
                return line[0]
        return None

    def is_draw(self) -> bool:
        """Checks for a draw"""
        full = all(cell != self.EMPTY
                   for row in self._cells for cell in row)
        return full and self.check_winner() is None

    def __str__(self) -> str:
        """Returns the field as a string"""
        rows = [" | ".join(row) for row in self._cells]
        sep = "\n--+---+--\n"
        return sep.join(rows)
