# quiz.py

class Quiz:
    """개별 퀴즈의 정보 및 정답 검증을 담당하는 클래스"""
    def __init__(self, question: str, choices: list[str], answer: int) -> None:
        self.question: str = question
        self.choices: list[str] = choices
        self.answer: int = answer

    def is_correct(self, user_choice: int) -> bool:
        """사용자가 입력한 번호가 정답인지 검증합니다."""
        return self.answer == user_choice
    
def get_default_quizzes() -> list[Quiz]:
    """초기 게임 제공용 기본 퀴즈 5개 목록"""

    return [
        Quiz(
            question="파이썬에서 리스트에 요소를 추가하는 메서드는?",
            choices=["add()", "append()", "push()", "insert_last()"],
            answer=2,
        ),
        Quiz(
            question="파이썬의 불변(Immutable) 순서형 데이터 타입은?",
            choices=["list", "dictionary", "set", "tuple"],
            answer=4,
        ),
        Quiz(
            question="함수의 반환값이 없음을 명시할 때 사용하는 타입 힌트는?",
            choices=["Void", "None", "Null", "Empty"],
            answer=2,
        ),
        Quiz(
            question="문자열 양쪽의 공백을 제거하는 파이썬 메서드는?",
            choices=["strip()", "trim()", "clean()", "cut()"],
            answer=1,
        ),
        Quiz(
            question="파이썬에서 객체가 생성될 때 자동으로 호출되는 생성자 메서드는?",
            choices=["__new__", "__init__", "__create__", "__start__"],
            answer=2,
        ),
    ]