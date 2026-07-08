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
        self._parser = parser or CommandParser()
        self._board = Board()
        self._game: Optional[Game] = None


    def validate_player_action(
            self, text: str) -> Optional[Tuple[int, int]]:
        """Validates the player's input before executing it
        
        :param text: The recognized raw text of the voice input
        :return: a valid move (row, column) or None
        """
        move = self._parser.interpret_input(text)
        if move is None:
            return None
        row, col = move
        if not self._board.is_cell_empty(row, col):
            return None
        return move
    
    def _finish_if_over(self, player: Player) -> bool:
        """Checks for a win or a draw and reports the end"""
        if self._board.check_winner() is not None:
            print(f"{player} won!")
            return True
        if self._board.is_draw():
            print("Draw!")
            return True
        return False
    
    def start_game(self) -> None:
        """Initializes and starts a new game"""
        player_one = Player("Player 1", "X")
        player_two = Player("Player 2", "o")
        self._game = Game(player_one, player_two)
        self._board.reset_board()

        print("Willkommen beim sprachgesteuerten TicTacToe!!")
        print(self._board)

        while True:
            player = self._game.get_current_player()
            print(f"\n{player} ist am Zug")

            text = self._recognizer.listen()
            if text.strip().lower() in _QUIT_WORDS:
                print("Spiel ist vorbei.")
                return
            
            move = self.validate_player_action(text)
            if move is None:
                print("Bitte versuche es noch einmal")
                continue
            
            row, col = move
            self._board.set_symbol(row, col, player.symbol)
            print(self._board)

            if self._finish_if_over(player):
                return
            self._game.next_turn()