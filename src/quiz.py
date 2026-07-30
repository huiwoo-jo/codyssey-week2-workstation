# src/quiz.py

class Quiz:
    """문제(question), 선택지(choices), 정답(answer)"""
    def __init__(self, question: str, choices: list[str], answer: int) -> None:
        self.question: str = question
        self.choices: list[str] = choices
        self.answer: int = answer

    def is_correct(self, user_choice: int) -> bool:
        """정답 검증"""
        return self.answer == user_choice

    def to_dict(self) -> dict:
        """JSON 저장을 위한 딕셔너리 변환"""
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Quiz":
        """딕셔너리로부터 Quiz 객체 생성"""
        return cls(
            question=data["question"],
            choices=data["choices"],
            answer=data["answer"]
        )


def get_default_quizzes() -> list[Quiz]:
    """초기 제공용 기본 퀴즈 5개"""
    return [
        Quiz("파이썬에서 리스트에 요소를 추가하는 메서드는?", ["add()", "append()", "push()", "insert_last()"], 2),
        Quiz("파이썬의 불변(Immutable) 순서형 데이터 타입은?", ["list", "dictionary", "set", "tuple"], 4),
        Quiz("함수의 반환값이 없음을 명시할 때 사용하는 타입 힌트는?", ["Void", "None", "Null", "Empty"], 2),
        Quiz("문자열 양쪽의 공백을 제거하는 파이썬 메서드는?", ["strip()", "trim()", "clean()", "cut()"], 1),
        Quiz("파이썬에서 객체가 생성될 때 자동으로 호출되는 생성자 메서드는?", ["__new__", "__init__", "__create__", "__start__"], 2),
    ]