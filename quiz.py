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