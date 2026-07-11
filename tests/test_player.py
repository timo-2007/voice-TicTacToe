"""Tests for the player class"""

from src.player import Player

def test_player_attributes():
    player = Player("Alice", "x")
    assert player.name == "Alice"
    assert player.symbol == "x"
    assert player.is_human is True

def test_player_str_uppercases_symbol():
    player = Player("Alice", "x")
    assert str(player) == "Alice (X)"