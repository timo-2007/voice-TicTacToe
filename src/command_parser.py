"""Contains the Commandparser class for interpreting commands"""


import re
from typing import Optional, Tuple

_NUMBER_WORDS = {
    "eins": 1, "zwei": 2, "drei": 3,
    "vier": 4, "fünf": 5,  "sechs": 6,
    "sieben": 7, "acht": 8, "neun": 9,
    "one": 1, "two": 2, "three": 3,
    "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9
}


class CommandParser:
    """Turns recognized text into a move (row, column)"""

    GRID_SIZE = 3

    def _extract_position(self, text: str) -> Optional[int]:
        """Finds the first valid field numer 1-9 in the text"""
        for token in re.findall(r"[a-zäöü]+|\d+", text):
            if token.isdigit():
                number = int(token)
            else:
                number = _NUMBER_WORDS.get(token, 0)
            if 1 <= number <= 9:
                return number
        return None
    
    def interpret_input(self, text: str) -> Optional[Tuple[int, int]]:
        """Analyzes given text and extracts the needed row and column
        :param text: the raw text recognized by the SpeechRecognizer 
        :return: tuple (row, column) or None
        """
        if not text:
            return None
        
        position = self._extract_position(text.lower())
        if position is None:
            return None
        
        row = (position - 1) // self.GRID_SIZE
        col = (position - 1) % self.GRID_SIZE
        return row, col