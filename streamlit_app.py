"""Streamlit UI for voice controlled TicTacToe"""

import streamlit as st
from streamlit_mic_recorder import speech_to_text

from src.board import Board
from src.command_parser import CommandParser
from src.game import Game
from src.player import Player

_LABELS = {"x": "❌", "o": "⭕", Board.EMPTY: " "}
_QUIT_WORDS = {"beenden", "ende", "stopp", "stop", "quit", "exit"}

def new_game() -> None:
    """Resets board and game in the session state"""
    st.session_state.board = Board()
    st.session_state.game = Game(Player("Player 1", "x"),
                                 Player("Player 2", "o"))
    st.session_state.winner = None
    st.session_state["stt_output"] = None


def ensure_state() -> None:
    """Creates a game on the first run"""
    if "board" not in st.session_state:
        new_game()


def make_move(row: int, col: int) -> None:
    """Applies a move for the current player if the cell is free"""
    board = st.session_state.board
    game = st.session_state.game

    if st.session_state.winner is not None:
        return
    if not board.is_cell_empty(row, col):
        return
    board.set_symbol(row, col, game.get_current_player().symbol)
    if board.check_winner() is not None:
        st.session_state.winner = game.get_current_player()
    elif board.is_draw():
        st.session_state.winner = "draw"
    else:
        game.next_turn()


def render_status() -> None:
    """Shows whose turn it is or the result"""
    winner = st.session_state.winner
    if winner == "draw":
        st.info("Draw!")
    elif winner is not None:
        st.success(f"{winner} won!")
    else:
        current = st.session_state.game.get_current_player()
        st.subheader(f"{current}'s turn")


def render_board() -> None:
    """Draws the 3x3 board as clickable buttons"""
    board = st.session_state.board
    for row in range(Board.SIZE):
        columns = st.columns(Board.SIZE)
        for col in range(Board.SIZE):
            label = _LABELS[board.get_symbol(row, col)]
            columns[col].button(
                label, key=f"cell_{row}_{col}",
                on_click=make_move, args=(row, col),
                use_container_width=True)


def render_voice_input() -> None:
    """Records a spoken move and applies it via the command parser"""
    text = speech_to_text(language="de", start_prompt="Speak move",
                          stop_prompt="Stop", just_once=True,
                          key="stt")
    if text:
        st.info(f"Heard: {text!r}")
        apply_move_from_text(text)


def apply_move_from_text(text: str) -> None:
    """Parses text into a move and applies it if the field is free"""
    if text.strip().lower() in _QUIT_WORDS:
        new_game()
        return
    move = CommandParser().interpret_input(text)
    if move is None:
        st.warning(f"Could not read a field (1-9) from {text!r}."
                   "Say 'Field <number> for better recognition")
        return
    row, col = move
    if not st.session_state.board.is_cell_empty(row, col):
        st.warning("Field already taken")
        return
    make_move(row, col)


def render_text_input() -> None:
    """Text fallback: type a field number or word, e.g. 5"""
    typed = st.chat_input("Feld eingeben")
    if typed:
        apply_move_from_text(typed)


def main() -> None:
    """Renders the whole Streamlit page"""
    st.title("Voice TicTacToe")
    ensure_state()
    render_voice_input()
    render_text_input()
    render_status()
    render_board()
    st.button("New game", on_click=new_game)


if __name__ == "__main__":
    main()
