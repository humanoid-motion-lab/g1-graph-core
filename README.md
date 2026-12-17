# G1 공통 그래프 엔진

정상·실패가 공유할 프로필, 입력 검증과 엔진 인터페이스의 초기 구조입니다.

담당은 **팀원 2·4**입니다. 공통 그래프 엔진과 분석 프로필를 관리합니다.

## 시작하기

Organization 초대 수락과 저장소 접근 확인 후 실행합니다.

```bash
gh auth status
gh repo clone humanoid-motion-lab/g1-graph-core
cd g1-graph-core
```

WSL2 Ubuntu 또는 Linux x86-64에서 Git, GitHub CLI, uv를 사용합니다. Python 3.12는 uv가 선택합니다.

```bash
uv sync --locked
uv run --locked ruff check .
uv run --locked pytest
```

[시작 프롬프트](docs/START_PROMPT.md)를 저장소 루트의 Codex에 전달합니다. 첫 Issue는 **G01 — 공통 그래프 인터페이스·프로필 교차 검토**로 준비합니다.

[엔진·프로필 규격](docs/WORKFLOW.md) · [DRAFT 프로필](configs/joint_graph.draft.json)

[팀 온보딩](https://github.com/humanoid-motion-lab/.github/blob/main/docs/ONBOARDING.md) · [협업 규칙](https://github.com/humanoid-motion-lab/.github/blob/main/CONTRIBUTING.md) · [인수인계](https://github.com/humanoid-motion-lab/.github/blob/main/docs/HANDOFF.md)
