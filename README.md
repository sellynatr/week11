# 성적 CSV 검증기

## ① 무엇을 하나요 (What · 현재 상태)

CSV 파일에서 학생의 이름과 점수를 읽고 유효한 데이터와 잘못된 데이터를 구분하는 프로그램입니다. 0~100 사이의 정수 점수만 허용하며, 잘못된 데이터는 제외하고 이유를 기록합니다. 평균과 학점 계산 기능은 아직 구현하지 않았습니다.

## ② 왜 만들었나요 (Why)

성적 CSV 파일에는 빈칸이나 잘못된 점수가 포함될 수 있기 때문에 데이터를 정확하게 처리하기 위해 만들었습니다. 같은 이름의 학생이 여러 번 나와도 삭제하지 않고 모두 보관합니다.

## ③ 어떻게 쓰나요 (How)

Python과 필요한 테스트 도구를 설치한 후 프로그램을 실행합니다.

```bash
python --version
python -m pip install --user -U pytest~=7.0 pytest-cov
set PYTEST_DISABLE_PLUGIN_AUTOLOAD=1
python load_scores.py scores.csv
```

실행 결과:
- 읽은 줄: 5개
- 건너뛴 줄: 5개

## ④ 어떻게 테스트하나요

다음 명령어로 테스트를 실행합니다.

```bash
python -m pytest test_load_scores.py -q
```

실제 결과: 12 passed

기본 테스트 11개와 추가 테스트 1개가 모두 통과했습니다.

AI 실험 파일인 test_bug_A.py와 test_bug_B.py는 비교를 위한 테스트 파일이며, 기본 테스트와 별도로 실행합니다.

## ⑤ 파일 구성

| 파일 | 설명 |
|---|---|
| load_scores.py | CSV 파일을 읽고 유효한 데이터와 제외한 데이터를 구분합니다. |
| scores.csv | 학생 성적 데이터가 들어 있는 파일입니다. |
| empty.csv | 헤더만 있는 파일입니다. |
| weird.csv | 예외적인 입력을 확인하기 위한 파일입니다. |
| test_load_scores.py | 프로그램의 정상 동작과 경계값을 검사합니다. |
| bug3_logic.py | find_max 함수가 포함된 파일입니다. |
| test_bug_A.py | AI 실험 2-A에서 작성한 테스트입니다. |
| test_bug_B.py | AI 실험 2-B에서 작성한 테스트입니다. |

## ⑥ 만든 사람과 AI 사용

- 만든 사람: Selin
- 사용한 AI 도구·모델: ChatGPT (GPT-6), GitHub Copilot 
- AI에게 도움받은 부분: README 작성, 코드 설명 및 테스트 결과 분석
- 내가 직접 판단·확인한 부분: 코드 실행, 테스트 결과 확인 및 오류 수정

## 라이선스

MIT License (LICENSE 파일 참고)