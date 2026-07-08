"""Integration test for GameController"""

from src.command_parser import CommandParser
from src.game_controller import GameController


class ScriptedRecognizer:
    """Replaces the voice input with a fixed list of moves"""

    def __init__(self, moves):
        self._moves = list(moves)

    def listen(self):
        return self._moves.pop(0)
    
    def test_controller_detects_win(capsys):
        recognizer = ScriptedRecognizer(["1", "1", "5", "2", "9", "3"])
        controller = GameController(recognizer, CommandParser())
        controller.start_game()
        output = capsys.readouterr().out
        assert "won" in output

    def test_controller_rejects_occupied_cell(capsys):
        recognizer = ScriptedRecognizer(["1", "1", "5", "2", "9", "3"])
        controller = GameController(recognizer, CommandParser())
        controller.start_game()
        output = capsys.readouterr().out
        assert "Invalid input" in output
        assert "won" in output