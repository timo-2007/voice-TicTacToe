"""Contains the Player class representing a single player"""


class Player:
    """Represents a player with name, symbol, and type"""

    def __init__(self, name: str, symbol: str,
                 is_human: bool = True) -> None:
        """Creates a player

        :param name: display name of the player
        :param symbol: game symbol, "X" or "O" 
        :param is_human: True
        """
        self.name = name
        self.symbol = symbol
        self.is_human = is_human

    def __str__(self) -> str:
        """Returns a readable description of the player"""
        return f"{self.name} ({self.symbol.upper()})"