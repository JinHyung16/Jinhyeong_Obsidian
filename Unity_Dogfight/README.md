# Dogfight (작업명 Arenago) — 이어서 하기

오토 배틀 로그라이크 덱빌딩. 1대1 자동 줄다리기, 5판 3선승. 원작 "아레나고"(Unity 프로토타입)의 후속.
코드 안의 이름공간 · 파일명은 아직 `Arenago` 그대로다 (제목 확정 W-1 전까지 바꾸지 않았다).

## 읽는 순서
1. `Arenago 기획서.md` — "게임 구조 v2" 절이 현재 기준 (v1 절은 기록). 측정 결과 · 던전 표 · 구현 현황
2. `개발 문서/작업 큐.md` — 할 일 · 도구 사용법 · 사용자 대기 항목
3. `스킬/카드 목록 (v2).md` — 카드 66장의 현재 수치 (생성물, 손으로 고치지 않는다)
4. `레퍼런스/Arenago 데이터 분석.md` — 원작 데이터 분석

## 폴더
| 위치 | 내용 |
|---|---|
| `Assets/Scripts/{Battle,Meta,UI,Editor,GameData}` | 전투 로직 · 저장 · 로비/드래프트 UI · 에디터 도구(시뮬 · 씬 빌더 · 플레이테스트) · DataLoader 컨테이너 |
| `Assets/GameData`, `_DataExporter/GameData` | 생성된 데이터 (JSON · CSV). 원본은 `Unity_Dogfight/개발 문서/시뮬/gen_data.py` (볼트) |
| `Assets/Resources/{UI,Fx}` | 창 프리팹, pixelfx 시트 |
| `C:\jinhyeong_project\pixelfx` | 이펙트 도구 (별도 저장소, 이동하지 않았다) |

## 상태 (2026-11-14)
컴파일 · 데이터 생성 · 씬 재생성 · 플레이 테스트(`Arenago.EditorTools.Playtest.Start`, 로비에서 던전 · 5판 3선승 · 결과 · 복귀)가 모두 통과했다. 옛 `Unity_Arenago` 폴더와 임시 로그는 지웠다.

## 주의
- 코드가 static 싱글턴에 의존하므로 **Enter Play Mode Options(도메인 리로드 끄기)를 꺼 둔다.** 켜면 두 번째 플레이부터 로비가 열리지 않는다.
- Unity 는 프로젝트당 한 프로세스만 연다. 에디터가 열려 있는 동안 같은 프로젝트로 배치 실행을 하지 않는다.
