# game.py

import json
import os
from src.quiz import Quiz, get_default_quizzes
from src.utils import get_validated_input

STATE_FILE = "state.json"

class QuizGame:
    """게임 진행 및 퀴즈 데이터(state.json) 관리를 담당하는 클래스"""

    def __init__(self) -> None:
        """QuizGame 인스턴스 생성 시 state.json에서 퀴즈 데이터 로드"""
        self.quizzes: list[Quiz] = []
        self.load_state()

    # --- [파일 저장 및 불러오기] ---
    def load_state(self) -> None:
        """state.json 파일에서 퀴즈 목록을 불러옴 (없을 경우 기본 데이터로 초기화)"""
        if os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    raw_quizzes = data.get("quizzes", [])
                    self.quizzes = [Quiz.from_dict(q) for q in raw_quizzes]
                    return
            except (json.JSONDecodeError, KeyError):
                print("⚠️ state.json 데이터 손상으로 기본 데이터로 초기화합니다.")

        # 파일이 없거나 손상된 경우 초기 기본 데이터 세팅 및 최초 저장
        self.quizzes = get_default_quizzes()
        self.save_state()

    def save_state(self) -> None:
        """현재 퀴즈 목록을 state.json 파일에 저장"""
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes]
        }
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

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
                print("\n[선택] 점수 확인 (구현 예정)")
            elif choice == 5:
                print("\n게임을 종료합니다. 이용해 주셔서 감사합니다!")
                break

    # --- [세부 기능 메서드] ---
    def start_quiz(self) -> None:
        """퀴즈 풀기 실행"""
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
            user_answer = get_validated_input("답을 선택하세요 (번호 입력): ", 1, len(quiz.choices))

            # 정답/오답 여부 출력
            if quiz.is_correct(user_answer):
                print("⭕ 정답입니다!")
                score += 1
            else:
                print(f"❌ 오답입니다. (정답: {quiz.answer}번)")

        # 최종 결과 출력
        self._display_result(score, len(self.quizzes))

    def add_quiz(self) -> None:
        """새 퀴즈 추가 및 state.json 영속화"""
        print("\n========================================")
        print("            ➕ 새 퀴즈 추가")
        print("========================================")

        while True:
            question = input("문제 내용을 입력하세요: ").strip()
            if question:
                break
            print("⚠️ 문제 내용은 비어 있을 수 없습니다.")

        choices = []
        for i in range(1, 5):
            while True:
                choice = input(f"선택지 {i}번을 입력하세요: ").strip()
                if choice:
                    choices.append(choice)
                    break
                print("⚠️ 선택지 내용은 비어 있을 수 없습니다.")

        answer = get_validated_input("정답 번호를 입력하세요 (1-4): ", 1, 4)

        new_quiz = Quiz(question=question, choices=choices, answer=answer)
        self.quizzes.append(new_quiz)

        # 퀴즈 추가 직후 state.json 저장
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

    def _display_result(self, score: int, total: int) -> None:
        """최종 결과 출력"""
        print("\n========================================")
        print("           🎉 퀴즈 종료 🎉")
        print("========================================")
        print(f"최종 점수: {score} / {total}점 (맞힌 개수: {score}개)")
        percentage = (score / total) * 100
        print(f"정답률: {percentage:.1f}%")
        print("========================================")