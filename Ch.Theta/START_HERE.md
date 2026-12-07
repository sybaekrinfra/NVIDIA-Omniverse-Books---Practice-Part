# 충북대학교 NVIDIA Omniverse 교육 · 실습 시작하기

CAD 데이터 활용 → USD 구조화 → 기본 물리 설정 → Python 제어·자동화 → 가상 장비 상태 시각화 순서로,
**하나의 공통 장면을 단계별로 확장**합니다. 실습은 Isaac Sim에서 진행합니다.

- [실행 준비](docs/SETUP.md) · [실습 기록지](docs/WORKSHEET.md) · [시작·복구 장면 목록](checkpoints/SCENES.md)
- [팀별 미니 프로젝트](docs/TEAM_PROJECT.md) · [자료 출처](docs/SOURCES.md) · [Kit-CAE 선택 안내](docs/KIT_CAE.md)

## Day 1

| 시간 | Part | 가이드 |
|---|---|---|
| 09:30 ~ 11:00 | Part 1. Orientation | [GUIDE](day1/part1_orientation/GUIDE.md) |
| | Part 2. Omniverse App UI 설명 / 조작 실습 | [GUIDE](day1/part2_ui/GUIDE.md) |
| 11:15 ~ 12:30 | Part 3. OpenUSD 설명 | [GUIDE](day1/part3_openusd/GUIDE.md) |
| | Part 4. Omniverse를 통한 USD 기능 실습 | [GUIDE](day1/part4_usd_features/GUIDE.md) |
| 13:30 ~ 15:00 | Part 5. 3D CAD 데이터 활용 및 Omniverse 기능 실습 | [GUIDE](day1/part5_cad/GUIDE.md) |
| 15:15 ~ 17:00 | Part 6. USD 데이터 구조화 및 Nucleus 협업 환경 이해 | [GUIDE](day1/part6_collaboration/GUIDE.md) |

## Day 2

| 시간 | Part | 가이드 |
|---|---|---|
| 09:30 ~ 11:00 | Part 1. Simulation Ready Asset 제작하기 | [GUIDE](day2/part1_simready/GUIDE.md) |
| | Part 2. CAD 데이터 Import, USD Hierarchy 정리 및 구조화 | [GUIDE](day2/part2_hierarchy/GUIDE.md) |
| 11:15 ~ 12:30 | Part 3. 물리 시뮬레이션의 이해 및 필요 속성 | [GUIDE](day2/part3_physics_concepts/GUIDE.md) |
| | Part 4. Collider, Rigid Body, Mass 설정 및 실습 | [GUIDE](day2/part4_physics_setup/GUIDE.md) |
| 13:30 ~ 15:00 | Part 5. Script Editor와 Python API 기반 USD Stage 제어 | [GUIDE](day2/part5_python/GUIDE.md) |
| | Part 6. Python 객체 속성 변경 및 시뮬레이션 자동화 | [GUIDE](day2/part6_automation/GUIDE.md) |
| 15:15 ~ 17:00 | Part 7. Digital Twin 기초 (가상 데이터 연계, 장비 상태 시각화) | [GUIDE](day2/part7_digital_twin/GUIDE.md) |

각 Part의 `GUIDE.md`가 기본 실습이고, `EXPANDED_LAB.md`는 시간이 남을 때 하는 확장 실습입니다.

## 실습 범위

- Digital Twin 실습은 실제 설비·센서와 연동하지 않고 **교육용 가상 데이터**로 상태를 시각화합니다.
- 로봇 관절 제어와 ROS 2 연동은 이번 과정에 포함하지 않습니다.
- CAD 변환 기능이 없거나 Nucleus 서버를 쓰지 않는 환경에서도, 제공된 USD와 로컬 Layer로 같은 핵심 개념을 실습합니다.

각 Python 예제는 Script Editor에서 파일 전체를 실행합니다. 결과 저장은 `scripts/13_save_result.py`,
비동기 작업 중단은 `scripts/06_stop_tasks.py`, CAD 코드 변환은 `scripts/14_cad_convert.py`를 사용합니다.
