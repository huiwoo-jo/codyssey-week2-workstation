# main.py

from src.game import QuizGame

def main() -> None:
    # QuizGame 생성 시 state.json을 자동으로 불러옵니다.
    game = QuizGame()
    game.run()


if __name__ == "__main__":
    main()