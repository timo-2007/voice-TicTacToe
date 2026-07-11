# voice-TicTacToe

Voice controlled TicTacToe (Fortgeschrittene Programmierung).

The game is controlled mainly by voice

## Project structure

```
src/
    board.py                # Logic
    game.py                 # Player control
    game_controller.py      # Game control
    player.py               # Player object
    speech_recognizer.py    # Voice input
    command_parser.py       # Command parsing
tests/                      # Unit- & Integrationtests
app.py                      # User Interface
```

## Installation

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

# How the game is played

In order to start, run

```
python app.py
```

Fields are numbered from 1 to 9:

```
1 2 3
4 5 6
7 8 9
```

Say or type (if voice input fails) the number you want your next placement to be.
The game can be stopped early by saying "quit" or "beenden".
 

 ## Graphical UI (Streamlit)

Alternatively to the Console there is a web-sruface with clickable fields, voice input, and text input:

```
streamlit run streamlit_app.py
```

Click on a field, type a number (1-9) or record your voice to make your next move-
Same logic as app.py, just with UI extension. 