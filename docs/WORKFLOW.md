# 공통 그래프 엔진과 프로필

[공통 계약](https://github.com/humanoid-motion-lab/motion-contracts)의 joint-sample, joint-graph-config, joint-graph와
team-run 형식을 버전·SHA로 고정합니다. `input.validate_samples`는 한 데이터셋/구간
배치의 중복 관측, 알 수 없는 관절, 수치·결측 규칙을 확인합니다. 디스크 스키마,
파일 해시, 원본·변환 시간축, 관절 순서와 로봇 구성은 어댑터에서 검증합니다.
`interfaces.GraphEngine`은 합의할 구현 경계를 제공합니다.

| 경계 | 후속 구현과 검증 |
| --- | --- |
| 입력 | 원본 URDF·시계열, 단위 rad/s·rad·N·m·s, 좌표와 quaternion, 이상값과 관측 마스크 |
| 관계 | Pearson·Spearman의 에피소드별 추정과 집계, 결측/상수 제외, 유효 에피소드 수, 지연 범위 및 방향 |
| 그래프 | PHYSICAL의 URDF 운동학 연결과 NORMAL/FAILURE 통계 연결을 별도 출력. LAGGED는 유향, DYNAMIC은 창별 |
| 지표 | 중심성 거리 변환과 커뮤니티 방법·seed, 추정·임계값 민감도 |
| 내보내기 | graph.json, GEXF, Nodes/Edges CSV ID 일치, 비음수 Weight와 signed_corr/signed_delta, run 및 해시 |

## 분석 프로필

`configs/joint_graph.draft.json`은 `g1-joint-graph-shared / 0.1.0-draft`입니다.
관절 구성·순서·좌표와 행동 단계/창, 샘플링과 전처리, 신호·관계 방법과 지연 부호,
가중치·임계값, 중심성·커뮤니티, 레이아웃·엔진은 합의 시 채웁니다.
기록 단위는 rad와 s이고 지연 출력은 ms입니다. 지연 부호의 방향 정의를 프로필에 기록합니다.
승인 프로필과 엔진 버전·SHA·레이아웃 ID를 정상·실패가 동일하게 사용하고 변경 시 양측을 재실행합니다.
프레임의 시간 의존성을 반영하고 임계값·방법 선택 근거를 보존합니다.

## 결과 인계

노드 CSV는 `Id,Label,body_region,mean_abs_error,valid_episodes`입니다.
엣지 CSV는 `Source,Target,Type,Weight,signed_corr,lag_ms,n_episodes,graph_kind,action_id,phase,signed_delta`입니다.
동일 노드 ID·레이아웃을 유지하고 동적 창은 graph.json의 window_id에 연결합니다.
정상과 실패 결과에 graph.json 및 입출력 hash, 공통 프로필과 engine SHA를 동봉합니다.
Phase 0-B에서는 입력 경계만 합성 자료로 검증하며, 통계·지표·출력 구현은 이후 승인 Issue에서 진행합니다.
