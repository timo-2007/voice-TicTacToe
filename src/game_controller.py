"""Contains the GameController class that runs the game"""

from typing import Optional, Tuple

from src.board import Board
from src.command_parser import CommandParser
from src.game import Game
from src.player import Player
from src.speech_recognizer import SpeechRecognizer

_QUIT_WORDS = {"beenden", "ende", "stopp", "stop"}


class GameController:
    """Central controller that coordinates all components"""

    def __init__(self, recognizer: Optional[SpeechRecognizer] = None,
                 parser: Optional[CommandParser] = None) -> None:
        """Creates the controller with optional dependencies"""
        self._recognizer = recognizer or SpeechRecognizer()
        self.parser = parser or CommandParser()
        self.board = Board()
        self._game: Optional[Game] = None