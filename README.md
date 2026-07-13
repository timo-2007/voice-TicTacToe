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

Get the code and install the dependencies. A virtual environment is
recommended so the native dependency (PyAudio) stays isolated from your
global Python.

```
git clone https://github.com/timo-2007/voice-TicTacToe.git
cd voice-TicTacToe

python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
```

Fields are numbered from 1 to 9:

```
1 2 3
4 5 6
7 8 9
```

## How to run

There are two ways to play:

### Option A: Graphical UI (Streamlit)

```
streamlit run streamlit_app.py
```

Opens a web page with a clickable board. Click a field, type a number
(1-9) in the input box, or record your voice to make your move.

### Option B: Console with voice (app.py)

```
python app.py
```

Say the number of the field you want to play. This option needs a
working microphone. The game can be stopped early by saying "quit" or "beenden".