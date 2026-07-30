# src/game.py

from datetime import datetime
import json
import os
import random
import sys
from src.quiz import Quiz, get_default_quizzes
from src.utils import (
    ReturnToMainMenu,
    get_quiz_answer_input,
    get_validated_input,
    get_validated_string_input,
    handle_global_commands,
)

STATE_FILE = "state.json"

class QuizGame:
    """게임 진행 및 퀴즈/점수 데이터(state.json) 관리를 담당하는 클래스"""

    def __init__(self) -> None:
        self.quizzes: list[Quiz] = []
        self.best_score: float = 0.0
        self.has_played: bool = False
        self.history: list[dict] = []
        self.load_state()

    # --- [파일 저장 및 불러오기] ---
    def load_state(self) -> None:
        """state.json 파일에서 퀴즈 목록, 최고 점수, 히스토리를 불러옴"""
        if os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)

                if not isinstance(data, dict):
                    raise ValueError(
                        "최상위 페이로드가 딕셔너리 형태가 아닙니다."
                    )

                raw_quizzes = data.get("quizzes")
                if not isinstance(raw_quizzes, list):
                    raise ValueError("quizzes 필드가 리스트 형태가 아닙니다.")
                self.quizzes = [Quiz.from_dict(q) for q in raw_quizzes]

                best_score = data.get("best_score", data.get("best_score", 0.0))
                if (
                    isinstance(best_score, bool)
                    or not isinstance(best_score, (int, float))
                    or best_score < 0
                ):
                    raise ValueError(
                        "best_score/best_score 필드는 0 이상의 숫자여야 합니다."
                    )
                self.best_score = float(best_score)

                has_played = data.get("has_played", False)
                if not isinstance(has_played, bool):
                    raise ValueError("has_played 필드는 불리언 형태여야 합니다.")
                self.has_played = has_played

                raw_history = data.get("history", [])
                if isinstance(raw_history, list):
                    self.history = raw_history
                else:
                    self.history = []

                return

            except (json.JSONDecodeError, KeyError, ValueError) as e:
                print(
                    f"⚠️ state.json 데이터 손상 또는 형식이 유효하지 않아 기본 데이터로 초기화합니다. ({e})"
                )

        self.quizzes = get_default_quizzes()
        self.best_score = 0.0
        self.has_played = False
        self.history = []
        self.save_state()

    def save_state(self) -> None:
        """원자적 쓰기(Atomic Write) 방식으로 state.json 안전하게 저장"""
        temp_file = f"{STATE_FILE}.tmp"
        data = {
            "best_score": self.best_score,
            "has_played": self.has_played,
            "history": self.history,
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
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
        print("4. 점수 및 기록 확인")
        print("5. 퀴즈 삭제")
        print("6. 퀴즈 종료 (또는 Q)")
        print("========================================")

    def run(self) -> None:
        """전체 게임 메인 실행 루프 (ReturnToMainMenu 예외 포획 적용)"""
        while True:
            try:
                self.display_menu()
                choice = get_validated_input("메뉴 선택 (1-6): ", 1, 6)

                if choice == 1:
                    self.start_quiz()
                elif choice == 2:
                    self.add_quiz()
                elif choice == 3:
                    self.list_quizzes()
                elif choice == 4:
                    self.show_score_menu()
                elif choice == 5:
                    self.delete_quiz()
                elif choice == 6:
                    print("\n 게임을 종료합니다. 이용해 주셔서 감사합니다!")
                    break

            except ReturnToMainMenu:
                print("\n↩️ 진행 중인 작업을 취소하고 메인 메뉴로 돌아갑니다.")
                continue

    # --- [세부 기능 메서드] ---
    def start_quiz(self) -> None:
        """퀴즈 풀기"""
        total_available = len(self.quizzes)
        if total_available == 0:
            print("\n⚠️ 등록된 퀴즈가 없습니다. 퀴즈를 먼저 추가해 주세요.")
            return

        print("\n========================================")
        print("            📝 퀴즈 시작")
        print("    (B: 이전 메뉴 / Q: 게임 종료)")
        print("========================================")
        print(f"현재 등록된 총 퀴즈 수: {total_available}개")

        question_count = get_validated_input(
            f"풀고 싶은 문제 수를 입력하세요 (1-{total_available}): ",
            1,
            total_available,
        )

        quizzes_to_play = self.quizzes.copy()
        random.shuffle(quizzes_to_play)
        quizzes_to_play = quizzes_to_play[:question_count]

        print(
            f"\n총 {len(quizzes_to_play)}문제를 시작합니다! (힌트: H, 이전 메뉴: B, 종료: Q / 힌트 사용 시 50% 감점)"
        )
        print("========================================")

        score = 0.0
        for idx, quiz in enumerate(quizzes_to_play, start=1):
            print(f"\n[문제 {idx}/{len(quizzes_to_play)}]")
            print(f"Q. {quiz.question}")

            for choice_idx, choice in enumerate(quiz.choices, start=1):
                print(f"  {choice_idx}) {choice}")

            hint_used = False
            while True:
                user_input = get_quiz_answer_input(
                    "답을 선택하세요 (1-4 입력, 힌트 보기: H, 힌트 사용 시 50% 감점): ",
                    1,
                    len(quiz.choices),
                )

                if user_input == "H":
                    if hint_used:
                        print("⚠️ 이미 이 문제의 힌트를 확인하셨습니다.")
                    else:
                        hint_text = (
                            quiz.hint
                            if quiz.hint
                            else "이 문제에는 등록된 힌트가 없습니다."
                        )
                        print(f"💡 [힌트]: {hint_text} (정답 시 0.5점 부여)")
                        hint_used = True
                    continue

                user_answer = int(user_input)
                break

            if quiz.is_correct(user_answer):
                earned_score = 0.5 if hint_used else 1.0
                print(f"⭕ 정답입니다! (+{earned_score}점)")
                score += earned_score
            else:
                print(f"❌ 오답입니다. (정답: {quiz.answer}번)")

        self._display_result(score, len(quizzes_to_play))

        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = {
            "played_at": now_str,
            "total_questions": len(quizzes_to_play),
            "score": score,
        }
        self.history.append(record)

        if not self.has_played or score > self.best_score:
            score_str = f"{score:g}"
            best_score_str = f"{self.best_score:g}"
            if not self.has_played:
                print(
                    f"\n🎉 첫 퀴즈 완료! 최고 점수가 등록되었습니다: {score_str}점"
                )
            else:
                print(
                    f"\n🎉 최고 점수가 갱신되었습니다! ({best_score_str}점 ➔ {score_str}점)"
                )

            self.best_score = score
            self.has_played = True
        else:
            if not self.has_played:
                self.has_played = True

        self.save_state()

    def add_quiz(self) -> None:
        """새 퀴즈 추가"""
        print("\n========================================")
        print("            ➕ 새 퀴즈 추가")
        print("    (B: 이전 메뉴 / Q: 게임 종료)")
        print("========================================")

        question = get_validated_string_input("문제 내용을 입력하세요: ")

        choices = []
        for i in range(1, 5):
            choice = get_validated_string_input(f"선택지 {i}번을 입력하세요: ")
            choices.append(choice)

        answer = get_validated_input("정답 번호를 입력하세요 (1-4): ", 1, 4)

        try:
            raw_hint = input(
                "힌트를 입력하세요 (선택 사항, Enter 시 건너뜀, B: 이전 메뉴): "
            ).strip()
            handle_global_commands(raw_hint)
            hint = raw_hint
        except (KeyboardInterrupt, EOFError):
            print(
                "\n\n⚠️ 프로그램 종료 요청이 감지되었습니다. 퀴즈를 종료합니다."
            )
            sys.exit(0)

        new_quiz = Quiz(
            question=question, choices=choices, answer=answer, hint=hint
        )
        self.quizzes.append(new_quiz)

        self.save_state()
        print(
            "\n✅ 새 퀴즈가 성공적으로 등록 및 state.json에 저장되었습니다!"
        )

    def list_quizzes(self) -> None:
        """등록된 퀴즈 목록 보기"""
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
            if quiz.hint:
                print(f"    💡 힌트: {quiz.hint}")

        print("\n========================================")

    def delete_quiz(self) -> None:
        """퀴즈 삭제"""
        print("\n========================================")
        print("            🗑️ 퀴즈 삭제")
        print("    (B: 이전 메뉴 / Q: 게임 종료)")
        print("========================================")

        if not self.quizzes:
            print("⚠️ 삭제할 퀴즈가 없습니다.")
            print("========================================")
            return

        for idx, quiz in enumerate(self.quizzes, start=1):
            print(f"[{idx}] {quiz.question}")

        print("========================================")
        target_idx = get_validated_input(
            f"삭제할 퀴즈 번호를 선택하세요 (1-{len(self.quizzes)}): ",
            1,
            len(self.quizzes),
        )

        selected_quiz = self.quizzes[target_idx - 1]
        print(f"\n선택된 퀴즈: Q. {selected_quiz.question}")

        raw_confirm = (
            get_validated_string_input("정말로 이 퀴즈를 삭제하시겠습니까? (y/N): ").strip()
        )
        handle_global_commands(raw_confirm)

        if raw_confirm.lower() == "y":
            deleted_quiz = self.quizzes.pop(target_idx - 1)
            self.save_state()
            print(
                f"\n✅ '{deleted_quiz.question}' 퀴즈가 삭제되고 state.json에 반영되었습니다."
            )
        else:
            print("\n❌ 퀴즈 삭제가 취소되었습니다.")

    def show_score_menu(self) -> None:
        """점수 및 기록 서브 메뉴"""
        print("\n========================================")
        print("         🏆 점수 및 기록 확인")
        print("    (B: 이전 메뉴 / Q: 게임 종료)")
        print("========================================")
        print("1. 최고 점수 확인")
        print("2. 전체 플레이 히스토리 보기")
        print("========================================")

        sub_choice = get_validated_input("선택 (1-2): ", 1, 2)
        if sub_choice == 1:
            self.show_best_score()
        elif sub_choice == 2:
            self.show_history()

    def show_best_score(self) -> None:
        """최고 점수 확인"""
        print("\n========================================")
        print("            🏆 최고 점수 확인")
        print("========================================")

        if not self.has_played:
            print(
                "⚠️ 아직 진행한 퀴즈 기록이 없습니다. (퀴즈를 풀고 점수를 등록해 보세요!)"
            )
        else:
            print(f"🥇 현재 최고 점수: {self.best_score:g}점")

        print("========================================")

    def show_history(self) -> None:
        """히스토리 기록 출력"""
        print("\n========================================")
        print("         📜 플레이 히스토리")
        print("========================================")

        if not self.history:
            print("⚠️ 저장된 플레이 히스토리가 없습니다.")
            print("========================================")
            return

        for idx, rec in enumerate(self.history, start=1):
            played_at = rec.get("played_at", "일자 미상")
            total = rec.get("total_questions", 0)
            score = rec.get("score", 0.0)
            print(
                f"[{idx}] {played_at} | 푼 문제 수: {total}개 | 획득 점수: {score:g}점"
            )

        print("========================================")

    def _display_result(self, score: float, total: int) -> None:
        """최종 결과 출력"""
        print("\n========================================")
        print("           🎉 퀴즈 종료 🎉")
        print("========================================")
        print(f"최종 점수: {score:g} / {total}점")
        percentage = (score / total) * 100
        print(f"정답률: {percentage:.1f}%")
        print("========================================")