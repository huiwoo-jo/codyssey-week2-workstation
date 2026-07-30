# src/game.py
import json
import os
import random
from src.quiz import Quiz, get_default_quizzes
from src.utils import get_validated_input, get_validated_string_input

STATE_FILE = "state.json"


class QuizGame:
    """게임 진행 및 퀴즈/점수 데이터(state.json) 관리를 담당하는 클래스"""

    def __init__(self) -> None:
        """QuizGame 인스턴스 생성 시 state.json에서 데이터 로드"""
        self.quizzes: list[Quiz] = []
        self.best_score: int = 0
        self.has_played: bool = False
        self.load_state()

    # --- [파일 저장 및 불러오기] ---
    def load_state(self) -> None:
        """state.json 파일에서 퀴즈 목록과 최고 점수를 불러옴"""
        if os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)

                if not isinstance(data, dict):
                    raise ValueError("최상위 페이로드가 딕셔너리 형태가 아닙니다.")

                # 1. quizzes 검증
                raw_quizzes = data.get("quizzes")
                if not isinstance(raw_quizzes, list):
                    raise ValueError("quizzes 필드가 리스트 형태가 아닙니다.")
                self.quizzes = [Quiz.from_dict(q) for q in raw_quizzes]

                # 2. best_score 검증
                best_score = data.get("best_score", 0)
                if not isinstance(best_score, int) or isinstance(best_score, bool) or best_score < 0:
                    raise ValueError("best_score 필드는 0 이상의 정수여야 합니다.")
                self.best_score = best_score

                # 3. has_played 검증
                has_played = data.get("has_played", False)
                if not isinstance(has_played, bool):
                    raise ValueError("has_played 필드는 불리언 형태여야 합니다.")
                self.has_played = has_played

                return

            except (json.JSONDecodeError, KeyError, ValueError) as e:
                print(f"⚠️ state.json 데이터 손상 또는 형식이 유효하지 않아 기본 데이터로 초기화합니다. ({e})")

        self.quizzes = get_default_quizzes()
        self.best_score = 0
        self.has_played = False
        self.save_state()

    def save_state(self) -> None:
        """임시 파일 작성 후 교체하는 원자적 쓰기(Atomic Write) 방식으로 state.json 안전하게 저장"""
        temp_file = f"{STATE_FILE}.tmp"
        data = {
            "best_score": self.best_score,
            "has_played": self.has_played,
            "quizzes": [quiz.to_dict() for quiz in self.quizzes]
        }

        try:
            with open(temp_file, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)

            os.replace(temp_file, STATE_FILE)
        except Exception as e:
            if os.path.exists(temp_file):
                os.remove(temp_file)
            print(f"⚠️ 파일 저장 중 오류가 발생했습니다: {e}")

    # --- [메뉴 및 메인 루프] ---
    def display_menu(self) -> None:
        """[화면] 게임 메뉴 표시"""
        print("\n========================================")
        print("        🎯 나만의 파이썬 퀴즈 게임 🎯")
        print("========================================")
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 퀴즈 종료")
        print("========================================")

    def run(self) -> None:
        """전체 게임 메인 실행 루프"""
        while True:
            self.display_menu()
            choice = get_validated_input("메뉴 선택 (1-5): ", 1, 5)

            if choice == 1:
                self.start_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.list_quizzes()
            elif choice == 4:
                self.show_best_score()
            elif choice == 5:
                print("\n게임을 종료합니다. 이용해 주셔서 감사합니다!")
                break

    # --- [세부 기능 메서드] ---
    def start_quiz(self) -> None:
        """퀴즈 풀기 (문제 수 선택 및 랜덤 출제 적용) 및 최고 점수 비교/갱신"""
        total_available = len(self.quizzes)
        if total_available == 0:
            print("\n⚠️ 등록된 퀴즈가 없습니다. 퀴즈를 먼저 추가해 주세요.")
            return

        print("\n========================================")
        print("            📝 퀴즈 시작")
        print("========================================")
        print(f"현재 등록된 총 퀴즈 수: {total_available}개")

        # 1. 풀 문제 수 선택 (1 ~ 전체 퀴즈 수)
        question_count = get_validated_input(
            f"풀고 싶은 문제 수를 입력하세요 (1-{total_available}): ",
            1,
            total_available,
        )

        # 2. 원본 리스트 복사 후 셔플 & 지정한 개수만큼 선택
        quizzes_to_play = self.quizzes.copy()
        random.shuffle(quizzes_to_play)
        quizzes_to_play = quizzes_to_play[:question_count]

        print(
            f"\n총 {len(quizzes_to_play)}문제를 시작합니다! (랜덤 추출 완료)"
        )
        print("========================================")

        score = 0
        for idx, quiz in enumerate(quizzes_to_play, start=1):
            print(f"\n[문제 {idx}/{len(quizzes_to_play)}]")
            print(f"Q. {quiz.question}")

            for choice_idx, choice in enumerate(quiz.choices, start=1):
                print(f"  {choice_idx}) {choice}")

            user_answer = get_validated_input(
                "답을 선택하세요 (번호 입력): ", 1, len(quiz.choices)
            )

            if quiz.is_correct(user_answer):
                print("⭕ 정답입니다!")
                score += 1
            else:
                print(f"❌ 오답입니다. (정답: {quiz.answer}번)")

        self._display_result(score, len(quizzes_to_play))

        # 최고 점수 비교 및 갱신
        if not self.has_played or score > self.best_score:
            if not self.has_played:
                print(
                    f"\n🎉 첫 퀴즈 완료! 최고 점수가 등록되었습니다: {score}점"
                )
            else:
                print(
                    f"\n🎉 최고 점수가 갱신되었습니다! ({self.best_score}점 ➔ {score}점)"
                )

            self.best_score = score
            self.has_played = True
            self.save_state()
        else:
            if not self.has_played:
                self.has_played = True
                self.save_state()

    def add_quiz(self) -> None:
        """새 퀴즈 추가 및 state.json 영속화"""
        print("\n========================================")
        print("            ➕ 새 퀴즈 추가")
        print("========================================")

        question = get_validated_string_input("문제 내용을 입력하세요: ")

        choices = []
        for i in range(1, 5):
            choice = get_validated_string_input(f"선택지 {i}번을 입력하세요: ")
            choices.append(choice)

        answer = get_validated_input("정답 번호를 입력하세요 (1-4): ", 1, 4)

        new_quiz = Quiz(question=question, choices=choices, answer=answer)
        self.quizzes.append(new_quiz)

        self.save_state()
        print("\n✅ 새 퀴즈가 성공적으로 등록 및 state.json에 저장되었습니다!")

    def list_quizzes(self) -> None:
        """등록된 퀴즈 목록 보기 (비어있을 경우 예외 처리)"""
        print("\n========================================")
        print("            📋 퀴즈 목록")
        print("========================================")

        if not self.quizzes:
            print("⚠️ 등록된 퀴즈가 없습니다.")
            print("========================================")
            return

        for idx, quiz in enumerate(self.quizzes, start=1):
            print(f"\n[{idx}] {quiz.question}")
            for choice_idx, choice in enumerate(quiz.choices, start=1):
                mark = " (정답)" if choice_idx == quiz.answer else ""
                print(f"    {choice_idx}) {choice}{mark}")

        print("\n========================================")

    def show_best_score(self) -> None:
        """최고 점수 확인"""
        print("\n========================================")
        print("            🏆 최고 점수 확인")
        print("========================================")

        if not self.has_played:
            print("⚠️ 아직 진행한 퀴즈 기록이 없습니다. (퀴즈를 풀고 점수를 등록해 보세요!)")
        else:
            print(f"🥇 현재 최고 점수: {self.best_score}점")

        print("========================================")

    def _display_result(self, score: int, total: int) -> None:
        """최종 결과 출력"""
        print("\n========================================")
        print("           🎉 퀴즈 종료 🎉")
        print("========================================")
        print(f"최종 점수: {score} / {total}점 (맞힌 개수: {score}개)")
        percentage = (score / total) * 100
        print(f"정답률: {percentage:.1f}%")
        print("========================================")