"""Tets for command parser"""

from src.command_parser import CommandParser


def test_digit_input():
    parser = CommandParser()
    assert parser.interpret_input("1") == (0, 0)
    assert parser.interpret_input("5") == (1, 1)
    assert parser.interpret_input("9") == (2, 2)


def test_german_words():
    parser = CommandParser()
    assert parser.interpret_input("drei") == (0, 2)
    assert parser.interpret_input("feld sieben") == (2, 0)


def test_invalid_input_returns_none():
    parser = CommandParser()
    assert parser.interpret_input("") is None
    assert parser.interpret_input("baustelle ist gebäude sanieren") is None
    assert parser.interpret_input("11") is None
