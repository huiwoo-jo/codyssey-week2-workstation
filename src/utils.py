# src/utils.py
import sys


def get_validated_input(prompt: str, min_val: int, max_val: int) -> int:
    """공통 숫자 입력 검증 함수: 오기입 처리, 범위 검증, Ctrl+C / EOF 예외 처리"""
    while True:
        try:
            raw = input(prompt).strip()

            if not raw:
                print("⚠️ 빈 입력입니다. 다시 입력해 주세요.")
                continue

            val = int(raw)
            if min_val <= val <= max_val:
                return val
            else:
                print(f"⚠️ {min_val}~{max_val} 사이의 숫자를 입력해 주세요.")

        except ValueError:
            print(
                "⚠️ 숫자로 변환할 수 없는 입력입니다. 올바른 숫자를 입력하세요."
            )

        except (KeyboardInterrupt, EOFError):
            print(
                "\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다."
            )
            sys.exit(0)


def get_validated_string_input(prompt: str) -> str:
    """공통 문자열 입력 검증 함수: 빈값 처리, Ctrl+C / EOF 예외 처리"""
    while True:
        try:
            raw = input(prompt).strip()
            if raw:
                return raw
            print("⚠️ 내용은 비어 있을 수 없습니다. 다시 입력해 주세요.")

        except (KeyboardInterrupt, EOFError):
            print(
                "\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다."
            )
            sys.exit(0)

def get_quiz_answer_input(prompt: str, min_val: int, max_val: int) -> str:
    """퀴즈 답 입력용 검증 함수 (1~4 숫자 또는 'H'/'h' 힌트 키 허용)"""
    while True:
        try:
            raw = input(prompt).strip()

            if not raw:
                print("⚠️ 빈 입력입니다. 다시 입력해 주세요.")
                continue

            if raw.upper() == "H":
                return "H"

            val = int(raw)
            if min_val <= val <= max_val:
                return str(val)
            else:
                print(f"⚠️ {min_val}~{max_val} 사이의 숫자를 입력해 주세요. (힌트: H)")

        except ValueError:
            print("⚠️ 숫자로 변환할 수 없는 입력입니다. 올바른 숫자를 입력하세요. (힌트: H)")

        except (KeyboardInterrupt, EOFError):
            print("\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다.")
            sys.exit(0)