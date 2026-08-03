# codyssey-week2-workstation

## 1. 프로젝트 개요

- **코디세이 AI 입학 연수 2기 2주차**
- **Mission E01-2** 컴퓨터에게 명령 내리는 말(파이썬) 처음 배우기

<br/>

## 2. 퀴즈 주제 및 선정 이유

- **[주제]** 개발자를 위한 상식 및 파이썬 기초 퀴즈
- **[선정 이유]** 프로그래밍 입문 과정에서 핵심이 되는 기본 개념 및 주요 용어를 게임 형태로 재미있게 복습하고 테스트해 볼 수 있도록 구성했습니다.

<br/>

## 3. 실행 환경 및 실행 방법

### 실행 환경
- **Platform:** VSCode 1.92.2
- **Language:** Python 3.14.6
- **Database/Dataset:** JSON (`state.json`)
- **Version Control:** Git v2.46.2

### 실행 방법

 별도의 외부 라이브러리 설치 없이 파이썬 표준 라이브러리만으로 동작

 
```bash
python3 main.py

```

<br/>

## 4. 수행 항목 체크리스트

### 기본 과제

* [x] Python CLI 기반 메뉴 및 입력 제어
* [x] 객체 지향 구조 적용 (`Quiz`, `QuizGame` 최소 2개 이상 클래스 구현)
* [x] 데이터 영속성 구현 (`state.json` UTF-8 파일 입출력)
* [x] 공통 입력 검증 및 예외 처리 (공백, 잘못된 입력 범위, `KeyboardInterrupt`, `EOFError`)
* [x] 데이터 파일 부재/손상 시 기본 데이터 자동 복구/초기화
* [x] Git 기초 명령어 7종 활용 (`init`, `add`, `commit`, `push`, `pull`, `checkout`, `clone`)
* [x] 기능 단위 최소 10개 이상의 의미 있는 커밋 및 브랜치 병합(`merge`) 기록

### 보너스 과제

* [x] 문제 무작위 출제 (`random.shuffle`)
* [x] 풀이 문제 수 사용자 선택 기능
* [x] 힌트 기능 및 힌트 사용 시 점수 차감(0.5점) 로직
* [x] 퀴즈 삭제 및 확인(`y/N`) 절차 구현
* [x] 플레이 히스토리 기록 (일시, 문제 수, 점수 저장)

### 자체 추가 기능
* [x] 글로벌 네비게이션 (`B`: 이전 메뉴, `Q`: 즉시 종료) 구현
* [x] 점수가 0점일 경우, 최고 점수 등록을 위한 플레이 상태 관리

<br/>

## 5. 주요 기능 목록

### 1. 글로벌 네비게이션 (`B` / `Q`)
- 풀이/추가/삭제 등 어느 단계에서든 `B` 입력 시 안전하게 메인 메뉴로 복귀
- `Q` 입력 시 프로그램을 즉시 종료

### 2. 퀴즈 풀기
- 무작위 순서로 문제를 출제하고 원하는 문제 수를 선택하여 풀이
- 문제는 랜덤한 순서로 출제
- 힌트(`H`) 확인 시 점수가 50% 차감되며, 풀이 완료 후 최고 점수를 자동으로 비교하여 갱신

### 3. 퀴즈 추가 & 목록 조회
- 문제, 4개 선택지, 정답, 선택적 힌트를 등록
- 전체 등록된 퀴즈 목록을 한눈에 조회

### 4. 퀴즈 삭제
- 등록된 퀴즈를 삭제할 수 있으며, 실수 방지를 위한 Confirmation(확인) 절차를 거칩니다.

### 5. 점수 확인 및 히스토리
- 역대 최고 점수 및 과거 게임 플레이 기록(일시, 정답 수, 점수)을 조회합니다.

### 6. 안전한 데이터 관리 (Atomic Write & Migration)
- 저장 중 비정상 종료 시 파일 손상을 방지하는 원자적 파일 교체 방식을 적용

### 7. 점수 및 첫 플레이 상태 관리 (`has_played`)
- 한번도 퀴즈를 풀지 않은 초기 상태와 플레이 완료 후의 상태를 구분
- 게임을 시작한 후 퀴즈를 푼 적이 없는 상태에서 [점수 확인] 메뉴에 접근 시 "아직 퀴즈를 풀지 않았습니다"라는 전용 안내 문구를 출력
- 첫 게임을 완료한 시점부터 최고 점수 및 통계를 정상 갱신·표시

<br/>

## 6. 파일 및 디렉토리 구조

```text

CODYSSEY-WEEK2-WORKSTATION/
├── .github/          # GitHub 설정 및 PR 템플릿 등
├── .vscode/          # VSCode 에디터 설정
├── src/              # 주요 소스코드 디렉토리
│   ├── game.py       # QuizGame 클래스 (전체 게임 흐름, CRUD 및 파일 I/O)
│   ├── quiz.py       # Quiz 클래스 (개별 퀴즈 모델 및 데이터 구조)
│   └── utils.py      # 공통 입력 검증, B/Q 글로벌 네비게이션 헬퍼
├── .gitattributes    # Git 속성 설정 파일
├── .gitignore        # Git 추적 제외 파일 (.env, __pycache__ 등)
├── main.py           # 프로그램 실행 Entry Point (메인 메뉴 루프)
├── README.md         # 프로젝트 문서
└── state.json        # 퀴즈 데이터, 최고 점수 및 히스토리 저장 파일

```

<br/>

## 7. 데이터 파일 스키마 (`state.json`)

`state.json` 파일은 프로젝트 루트에 자동 생성 및 유지되며, UTF-8 인코딩을 기본으로 합니다.

### 스키마 구조

```json
{
    "best_score": 1.5,
    "has_played": true,
    "history": [
        {
            "played_at": "2026-07-30 13:28:09",
            "total_questions": 4,
            "score": 1.0
        },
    ],
    "quizzes": [
        {
            "question": "Python에서 리스트에 요소를 추가하는 메서드는?",
            "choices": ["append()", "push()", "add()", "insert_last()"],
            "answer": 1,
            "hint": "a로 시작하는 6자리 영단어입니다."
        }
    ],
}

```

<br/>

## 8. CLI 실행 화면

### 8-1. 메인 메뉴 및 데이터 로드
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/c233e188-57a3-4089-8339-af23d31d59ea" />

---

### 8-2. 퀴즈 풀기 및 힌트 사용
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/93863f27-9077-4e1d-896f-66f6d562a8f1" />

---
### 8-3. 퀴즈 결과 확인
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/a3d85e27-fae5-4e94-963e-ee58f0a10c1c" />

---

### 8-4. 퀴즈 추가
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/7da5d2cc-7596-4a51-9b78-4043454cd71d" />

---
## 8-5. 퀴즈 목록 확인
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/36d5c5a1-532b-41de-b6b6-d597f4bb5090" />

---

### 8-6. 최고 점수 확인
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/1c3bd1a5-1371-47dc-95e2-0641c6ba8bf7" />

---
### 8-7. 점수 기록 확인
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/0f7dc764-de45-4c4c-b9d6-0cf008eec882" />

---
### 8-8. 퀴즈 삭제
[삭제 취소]
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/6fb03b3a-0955-4f32-9b4b-0661514a779a" />

[삭제 진행]
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/075440f4-54e5-42d6-b739-c2b9d1de3942" />
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/b8d8ba1e-85c9-48b7-9197-f82a258bd83a" />


---

### 8-8. 뒤로가기 
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/a34f5948-fdab-4f39-b3d8-be331581526e" />

---
### 8-9. 종료
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/6c5cbe48-e630-46b8-9419-1e45bbb4ec12" />


<br/>

## 9. 트러블슈팅 및 개선 사항

### [Troubleshooting 1] 초기 실행 시 최고 점수 표시 예외 및 불명확한 데이터 상태 처리

<b>[문제 상황]</b><br/>
프로그램 최초 실행 후 퀴즈를 단 한 번도 풀지 않은 상태에서 [점수 확인] 메뉴 선택 시, 데이터 유무와 상관없이 `0점` 또는 잘못된 초기값이 출력되거나 예외 상황이 처리되지 않는 문제 발생.

<b>[원인 가설]</b><br/>
최고 점수를 나타내는 숫자 변수(`best_score`)만으로는 "점수가 진짜 0점인 경우"와 "아직 게임을 플레이하지 않은 상태"를 구별할 상태 값이 없었을 것이다.

<b>[해결 방안]</b><br/>
`QuizGame` 내에 `has_played` (Boolean) 상태 플래그를 도입하여 `state.json`에 함께 저장/로드하도록 개선

- `has_played == False`: 퀴즈를 풀지 않은 상태를 명확히 판별하여 예외 안내 메시지 출력
- 퀴즈를 1회 이상 완료 시 `has_played`를 `True`로 전환하고 데이터 저장
- 저장된 데이터 파싱 시 `has_played` 키가 없는 구버전 데이터는 기록(히스토리/점수) 유무를 확인해 자동으로 `True/False` 값을 마이그레이션(Fallback) 처리함

---

### [Troubleshooting 2] 삭제 확인 시 raw `input()` 사용으로 인한 예외 미처리

<b>[문제 상황]</b><br/>
퀴즈 삭제 확인(`y/N`) 단계에서 `Ctrl+C` 또는 `Ctrl+D` 입력 시 스택 트레이스(Stack trace)가 노출되며 비정상 종료된다.

<b>[원인 가설]</b><br/>
다른 메뉴와 달리 파이썬 기본 `input()`을 그대로 사용하여 `KeyboardInterrupt` / `EOFError` 예외를 래핑하지 못했을 것이다.

<b>[해결 방안]</b><br/>
공통 입력 검증 헬퍼 함수(`get_validated_string_input`)로 교체하여 임의 예외 상황에서도 스택 트레이스 없이 안전하고 우아하게 종료(Graceful Exit)되도록 일관성 확보.


<br/>

## 10. Git Log
<img width="1470" height="923" alt="image" src="https://github.com/user-attachments/assets/d384a22f-4599-4491-bc33-102ef09dc751" />

