"""Contains the game class handling the turn order"""


from src.player import Player

class Game:
    """Handles the flow and the switching of players"""

    def __init__(self, player_one: Player, player_two: Player) -> None:
        """Initializes the game with two players"""
        self._players = (player_one, player_two)
        self._current_index = 0