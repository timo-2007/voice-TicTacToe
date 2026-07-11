"""Entry point for the voice-controlled TicTacToe game"""


from src.game_controller import GameController


def main() -> None:
    """Starts a new session"""
    controller = GameController()
    controller.start_game()


if __name__ == "__main__":
    main()
