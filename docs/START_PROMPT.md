# Codex 시작 프롬프트 — g1-graph-core

아래 내용을 저장소 루트에서 Codex에 전달합니다.

```text
내 담당은 팀원 2·4이며 저장소는 g1-graph-core다. README.md, AGENTS.md, docs/WORKFLOW.md,
Organization의 협업·데이터·인수인계 규칙을 읽고 입력과 담당 경계를 요약하라.
WSL2 Ubuntu 또는 Linux x86-64에서 기존 gh 인증과 uv를 확인하고 `uv sync --locked`를 실행한다.
첫 Issue 초안 제목은 “G01 — 공통 그래프 인터페이스·프로필 교차 검토”다. 목표, 입력·라이선스, 범위, 출력,
재현 가능한 완료 기준, 담당자와 검토자를 적어라. 승인된 Issue에는
analysis/issue-<번호>-<설명> 또는 feat/issue-<번호>-<설명> 브랜치로 작업하라.
G01에서 승인된 URDF/시계열의 조사 담당자와 신호 가용성·시간축·결측 조건을 합의하라.
공통 프로필 초안의 설정과 단위·방향 규칙을 검토하고 합성 표본으로 입력 경계를 점검하라.
후속 엔진 구현 Issue에 Pearson/Spearman/지연, 물리/통계 계층, 지표 및 GEXF/CSV
검증 과제를 나누고 두 담당자의 프로필 승인 기준을 작성하라.
`uv run --locked ruff check .`와 `uv run --locked pytest`를 실행하고 로컬·호스팅 결과를 각각 기록한다.
출력 경로, 승인 대상 commit과 run ID, 계약/설정 버전, 입출력 SHA-256,
재현 명령, 접근 제한과 미충족 조건을 남겨라. 실제 입력이 없으면 BLOCKED로
기록하고 합성 검증을 명시하라. 후속 단계는 해당 Issue 범위에서만 착수하라.
팀 공통 인수인계 양식으로 승인 결과를 전달하고 교차 검토를 요청하라.
```
