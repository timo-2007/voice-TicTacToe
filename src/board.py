class Board:

    SIZE = 3
    EMPTY = " "

    def __init__(self) -> None:
        """Creates empty board"""
        self.cells = [[self.EMPTY] * self.SIZE] * self.SIZE

    def reset_board(self) -> None:
        """Reset the board"""
        self.cells = [[self.EMPTY] * self.SIZE] * self.SIZE