"""Tests for the Game class"""

from src.game import Game
from src.player import Player

def _make_game():
    return Game(Player("One", "x"), Player("Two", "o"))

def test_first_player_is_active():
    game = _make_game()
    assert game.get_current_player().symbol == "x"

def test_next_turn_switches_player():
    game = _make_game()
    game.next_turn()
    assert game.get_current_player().symbol == "o"

def test_two_turns_return_to_first_player():
    game = _make_game()
    game.next_turn()
    game.next_turn()
    assert game.get_current_player().symbol == "x"