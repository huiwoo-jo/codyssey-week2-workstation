# game.py
from quiz import Quiz

class QuizGame:
    """퀴즈 게임의 진행, 정답 판정, 결과 계산을 담당"""

    def __init__(self, quizzes: list[Quiz]) -> None:
        """퀴즈 데이터 호출"""
        self.quizzes: list[Quiz] = quizzes

    def start(self) -> None:
        """퀴즈 풀기 전체 흐름 실행"""
        # 퀴즈가 없는 경우 예외 처리
        if not self.quizzes:
            print("\n⚠️ 등록된 퀴즈가 없습니다. 퀴즈를 먼저 추가해 주세요.")
            return

        print(f"\n총 {len(self.quizzes)}문제를 시작합니다!")
        print("========================================")

        score = 0

        # 퀴즈 출제 루프
        for idx, quiz in enumerate(self.quizzes, start=1):
            print(f"\n[문제 {idx}/{len(self.quizzes)}]")
            print(f"Q. {quiz.question}")

            # 선택지 출력
            for choice_idx, choice in enumerate(quiz.choices, start=1):
                print(f"  {choice_idx}) {choice}")

            # 정답 입력 받기 및 예외 처리
            user_answer = self._get_user_choice(len(quiz.choices))

            # 정답/오답 여부 출력
            if quiz.is_correct(user_answer):
                print("⭕ 정답입니다!")
                score += 1
            else:
                print(f"❌ 오답입니다. (정답: {quiz.answer}번)")

        # 최종 결과 출력
        self._display_result(score, len(self.quizzes))

    def _get_user_choice(self, total_choices: int) -> int:
        """사용자로부터 유효한 선택지 번호를 입력받습니다."""
        while True:
            raw_input = input("답을 선택하세요 (번호 입력): ").strip()
            if raw_input.isdigit():
                choice = int(raw_input)
                if 1 <= choice <= total_choices:
                    return choice
            print(f"⚠️ 1부터 {total_choices} 사이의 숫자를 입력해주세요.")

    def _display_result(self, score: int, total: int) -> None:
        """최종 결과 출력"""
        print("\n========================================")
        print("           🎉 퀴즈 종료 🎉")
        print("========================================")
        print(f"최종 점수: {score} / {total}점 (맞힌 개수: {score}개)")
        percentage = (score / total) * 100
        print(f"정답률: {percentage:.1f}%")
        print("========================================")