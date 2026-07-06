# voice-TicTacToe

Sprachgesteuertes TicTacToe - Prüfungsleistung für Fortgeschrittene Programmierung (Python).

Das Spiel wird über Sprache gesteuert: Ein Spracherkennungsmodul nimmt die Eingabe auf, ein Parser wandelt sie in einen Spielzug um und ein zentraler Controller steuert den Ablauf.

## Projektstruktur

```
src/
    board.py                # Spielfelf-Logik
    game.py                 # Spielerwechsel
    game_controller.py      # zentrale Steuerung
    player.py               # Spielerobjekt
    speech_recognizer.py    # Spracheingabe
    command_parser.py       # Befehlserkennung
tests/                      # Unit- und Integrationtests
app.py                      # User Interface
```

## Installation

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
