"""Tests for the Board class"""

from src.board import Board


def test_new_board_is_empty():
    board = Board()
    for row in range(Board.SIZE):
        for col in range(Board.SIZE):
            assert board.is_cell_empty(row, col)


def test_set_symbol_only_changes_one_cell():
    board = Board()
    board.set_symbol(0, 0, "X")
    assert not board.is_cell_empty(0, 0)
    assert board.is_cell_empty(1, 0)
    assert board.is_cell_empty(2, 0)


def test_check_winner_row():
    board = Board()
    for col in range(Board.SIZE):
        board.set_symbol(0, col, "X")
    assert board.check_winner() == "X"


def test_check_winner_column():
    board = Board()
    for row in range(Board.SIZE):
        board.set_symbol(row, 1, "O")
    assert board.check_winner() == "O"


def test_check_winner_main_diagonal():
    board = Board()
    for i in range(Board.SIZE):
        board.set_symbol(i, i, "X")
    assert board.check_winner() == "X"


def test_check_winner_second_diagonal():
    board = Board()
    for i in range(Board.SIZE):
        board.set_symbol(i, Board.SIZE - 1 - i, "O")
    assert board.check_winner() == "O"


def test_draw():
    board = Board()
    moves = [
        (0, 0, "X"), (0, 1, "O"), (0, 2, "X"),
        (1, 0, "X"), (1, 1, "O"), (1, 2, "O"),
        (2, 0, "O"), (2, 1, "X"), (2, 2, "X"),
    ]
    for row, col, symbol in moves:
        board.set_symbol(row, col, symbol)
    assert board.check_winner() is None
    assert board.is_draw()

def test_get_symbol():
    board = Board()
    board.set_symbol(0, 0, "X")
    assert board.get_symbol(0, 0) == "X"
    assert board.get_symbol(1, 1) == Board.EMPTY
    
