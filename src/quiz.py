# src/quiz.py

class Quiz:
    """단일 퀴즈 데이터 모델"""

    def __init__(
        self, question: str, choices: list[str], answer: int, hint: str = ""
    ) -> None:
        self.question: str = question
        self.choices: list[str] = choices
        self.answer: int = answer
        self.hint: str = hint

    def is_correct(self, user_choice: int) -> bool:
        """정답 검증"""
        return self.answer == user_choice

    def to_dict(self) -> dict:
        """JSON 저장을 위한 딕셔너리 변환"""
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer,
            "hint": self.hint,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Quiz":
        """딕셔너리로부터 Quiz 객체 생성 및 데이터 유효성 검증"""
        if not isinstance(data, dict):
            raise ValueError("Quiz 데이터는 딕셔너리 형태여야 합니다.")

        question = data.get("question")
        choices = data.get("choices")
        answer = data.get("answer")
        hint = data.get("hint", "")

        if not isinstance(question, str) or not question.strip():
            raise ValueError("유효하지 않은 question 필드입니다.")

        if not isinstance(choices, list) or len(choices) != 4:
            raise ValueError("choices는 4개의 항목을 가진 리스트여야 합니다.")
        for choice in choices:
            if not isinstance(choice, str) or not choice.strip():
                raise ValueError("각 선택지는 비어있지 않은 문자열이어야 합니다.")

        if not isinstance(answer, int) or isinstance(answer, bool):
            raise ValueError("answer는 정수형이어야 합니다.")
        if not (1 <= answer <= 4):
            raise ValueError("answer는 1과 4 사이의 숫자여야 합니다.")

        if not isinstance(hint, str):
            hint = ""

        return cls(
            question=question.strip(),
            choices=[c.strip() for c in choices],
            answer=answer,
            hint=hint.strip(),
        )

def get_default_quizzes() -> list[Quiz]:
    """초기 제공용 기본 퀴즈 5개"""
    return [
        Quiz(
            "파이썬에서 리스트에 요소를 추가하는 메서드는?",
            ["add()", "append()", "push()", "insert_last()"],
            2,
            "a로 시작하며 덧붙인다는 뜻을 가진 단어입니다.",
        ),
        Quiz(
            "파이썬의 불변(Immutable) 순서형 데이터 타입은?",
            ["list", "dictionary", "set", "tuple"],
            4,
            "소괄호 ()를 사용하여 선언합니다.",
        ),
        Quiz(
            "함수의 반환값이 없음을 명시할 때 사용하는 타입 힌트는?",
            ["Void", "None", "Null", "Empty"],
            2,
            "파이썬에서 '값이 없음'을 나타내는 대표적인 키워드입니다.",
        ),
        Quiz(
            "문자열 양쪽의 공백을 제거하는 파이썬 메서드는?",
            ["strip()", "trim()", "clean()", "cut()"],
            1,
            "벗겨내다라는 뜻을 가진 단어입니다.",
        ),
        Quiz(
            "파이썬에서 객체가 생성될 때 자동으로 호출되는 생성자 메서드는?",
            ["__new__", "__init__", "__create__", "__start__"],
            2,
            "initialize(초기화)의 약자입니다.",
        ),
    ]