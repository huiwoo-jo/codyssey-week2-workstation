# src/utils.py
import sys

class ReturnToMainMenu(Exception):
    """이전 메뉴(메인 메뉴)로 돌아가기 위한 커스텀 예외"""

    pass

def handle_global_commands(raw_input: str) -> None:
    """Q(종료) 및 B(이전 메뉴) 입력 시 글로벌 명령 처리"""
    cmd = raw_input.strip().upper()
    if cmd == "Q":
        print("\n👋 프로그램을 종료합니다. 이용해 주셔서 감사합니다!")
        sys.exit(0)
    elif cmd == "B":
        raise ReturnToMainMenu()

def get_validated_input(prompt: str, min_val: int, max_val: int) -> int:
    """정수 범위 검증 입력 함수 (B: 이전 메뉴, Q: 종료 지원)"""
    while True:
        try:
            raw = input(prompt).strip()
            handle_global_commands(raw)

            if not raw:
                print("⚠️ 빈 입력입니다. 다시 입력해 주세요.")
                continue

            val = int(raw)
            if min_val <= val <= max_val:
                return val
            else:
                print(
                    f"⚠️ {min_val}~{max_val} 사이의 숫자를 입력해 주세요. (B: 이전 메뉴, Q: 종료)"
                )

        except ValueError:
            print(
                "⚠️ 숫자로 변환할 수 없는 입력입니다. (B: 이전 메뉴, Q: 종료)"
            )

        except (KeyboardInterrupt, EOFError):
            print(
                "\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다."
            )
            sys.exit(0)

def get_validated_string_input(prompt: str) -> str:
    """비어있지 않은 문자열 입력 검증 함수 (B: 이전 메뉴, Q: 종료 지원)"""
    while True:
        try:
            raw = input(prompt).strip()
            handle_global_commands(raw)

            if raw:
                return raw
            print("⚠️ 내용이 비어있습니다. 다시 입력해 주세요.")

        except (KeyboardInterrupt, EOFError):
            print(
                "\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다."
            )
            sys.exit(0)

def get_quiz_answer_input(prompt: str, min_val: int, max_val: int) -> str:
    """퀴즈 답 입력용 검증 함수 (1~4 숫자, H: 힌트, B: 이전 메뉴, Q: 종료, 힌트 사용 시 50% 감점)"""
    while True:
        try:
            raw = input(prompt).strip()
            handle_global_commands(raw)

            if not raw:
                print("⚠️ 빈 입력입니다. 다시 입력해 주세요.")
                continue

            if raw.upper() == "H":
                return "H"

            val = int(raw)
            if min_val <= val <= max_val:
                return str(val)
            else:
                print(
                    f"⚠️ {min_val}~{max_val} 사이의 숫자를 입력해 주세요. (H: 힌트, B: 이전 메뉴, Q: 종료, 힌트 사용 시 50% 감점)"
                )

        except ValueError:
            print(
                "⚠️ 올바른 숫자를 입력하세요. (H: 힌트, B: 이전 메뉴, Q: 종료, 힌트 사용 시 50% 감점)"
            )

        except (KeyboardInterrupt, EOFError):
            print(
                "\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다."
            )
            sys.exit(0)