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
