# main.py

from game import QuizGame
from quiz import Quiz, get_default_quizzes
import sys

def get_validated_input(prompt: str, min_val: int, max_val: int) -> int:
    """공통 입력 검증 함수: 오기입 처리, 범위 검증, Ctrl+C / EOF 예외 처리"""
    while True:
        try:
            """[조건] 입력 앞뒤 공백 제거 후 처리한다."""
            raw = input(prompt).strip()

            """[조건] 빈 입력인 경우 안내 메시지 출력 후 재입력 흐름으로 복귀한다."""
            if not raw:
                print("⚠️ 빈 입력입니다. 다시 입력해 주세요.")
                continue

            """[조건] 허용 범위 밖 숫자 입력 시 안내 메시지 출력 후 재입력 흐름으로 복귀한다."""
            val = int(raw)
            if min_val <= val <= max_val:
                return val
            else:
                print(f"⚠️ {min_val}~{max_val} 사이의 숫자를 입력해 주세요.")

        except ValueError: 
            """[조건] 숫자 변환 실패 시 안내 메시지 출력 후 재입력 흐름으로 복귀한다."""
            print("⚠️ 숫자로 변환할 수 없는 입력입니다. 올바른 숫자를 입력하세요.")
        
        except (KeyboardInterrupt, EOFError):
            """[조건] 프로그램 실행 중 비정상 종료를 하지 않도록 처리한다."""
            print("\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다.")
            sys.exit(0)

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

    """출력 확인용 임시 데이터"""
    print(f"✅ 기본 퀴즈 {len(quizzes)}개가 정상 로드되었습니다.")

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