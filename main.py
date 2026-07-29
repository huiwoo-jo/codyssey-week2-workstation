# main.py

from src.game import QuizGame
from src.quiz import Quiz, get_default_quizzes
from src.utils import get_validated_input

def display_menu() -> None:
    """[화면] 게임 메뉴 선택"""
    print("\n========================================")
    print("        🎯 나만의 파이썬 퀴즈 게임 🎯")
    print("========================================")
    print("1. 퀴즈 풀기")
    print("2. 퀴즈 추가")
    print("3. 퀴즈 목록")
    print("4. 점수 확인")
    print("5. 퀴즈 종료")
    print("========================================")

def main() -> None:
    quizzes: list[Quiz] = get_default_quizzes()

    while True:
        display_menu()
        choice = get_validated_input("메뉴 선택 (1-5): ", 1, 5)

        if choice == 1:
            # QuizGame 객체 생성 및 퀴즈 시작
            game = QuizGame(quizzes)
            game.start()
        elif choice == 2:
            print("\n[선택] 퀴즈 추가 (구현 예정)")
        elif choice == 3:
            print("\n[선택] 퀴즈 목록 (구현 예정)")
        elif choice == 4:
            print("\n[선택] 점수 확인 (구현 예정)")
        elif choice == 5:
            print("\n게임을 종료합니다. 이용해 주셔서 감사합니다!")
            break

if __name__ == "__main__":
    main()