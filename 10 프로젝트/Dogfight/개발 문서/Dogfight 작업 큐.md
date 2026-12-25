# 큐: Arenago

위에서부터 순서대로 한다. 끝난 항목은 지운다 (기록은 남기지 않는다). 기획 원본은 `10 프로젝트/Dogfight/Arenago 기획서.md` (볼트). 구현 저장소 `C:\jinhyeong_project\Unity_Dogfight`.

## 도구 (밸런스는 손이 아니라 측정으로)

| 무엇 | 어떻게 |
|---|---|
| 데이터 생성 | `_DataExporter/GameData/` CSV 를 고친다 (지금 값은 [[Arenago 카드 66 수치]], [[Arenago 규칙 상수]]) → Unity `Tools > GameData > Data Generate` (배치: `-executeMethod Game_DataLoader.DbGenerator.Generate`) |
| 5판 3선승 시뮬 | `-executeMethod Arenago.EditorTools.BattleSimRunner.Match -arenagoN 4000 [-arenagoGear 3 -arenagoEnemy 6 -arenagoRankA 0 -arenagoRankB 1] [-arenagoSet "FallAt=6;RoundPower=1\|1.5\|2.2\|3.2\|4.5"]` → `Logs/arenago_match_report.txt`, `arenago_card_wr.csv` |
| 카드 자동 보정 | `Logs/arenago_card_wr.csv` 의 승률을 [[Arenago 카드 자동 보정 규칙]] 에 넣어 `Tune` 열을 고친다 (시뮬 → 보정 → 생성 반복) |
| 전체 흐름 검증 | `-executeMethod Arenago.EditorTools.Playtest.Start` (그래픽 필요). 로비 5탭 → 영웅, 장비, 카드팩, 출전 카드 → 던전 → 5판 3선승 → 결과 → 로비 |
| 씬, 프리팹 재생성 | `-executeMethod Arenago.EditorTools.SceneBuilder.Build` |
- Unity 는 프로젝트당 한 프로세스만 연다. 시뮬이 도는 동안 같은 프로젝트로 다른 배치를 돌리지 않는다.
- 스크립트 문자열에 백슬래시를 넣지 않는다 (셸을 거치며 깨진다). 파이썬, C# 파일은 Write/Edit 도구로 쓴다.

## B. 밸런싱: 기준은 기획서 "게임 구조 v2"

| # | 할 일 | 완료 기준 |
|---|---|---|
| B-1 | 연쇄(1.5초, +5%), 격화(×0.6), 역전 보정(0.3) 체감 | 사용자 판정 |
| B-2 | 경제는 측정함: 장비 4칸을 전부 전설 Lv10 으로 올리는 데 약 300판(약 10시간). 카드팩, 무기 강화는 빼고 센 값이라 실제로는 더 걸린다. 지금 값이 적당한지는 사용자 판정 | 사용자 판정 |

## A. 스킬, 아트

| # | 할 일 | 완료 기준 |
|---|---|---|
| A-1 | pixelfx 나머지 이펙트(합성, 낙하, 승리 등)를 같은 방식으로: `node tools/render.mjs <분류>/<이름> --sheet` → `Resources/Fx/<이름>.png` + `<이름>.json.txt` → `FxPlayer.Play(이름, 위치)` (치명타 `crit-hit` 은 연결됨) | 이펙트별 캡처 |
| A-2 | 영웅, 카드 아이콘이 모두 사각형이다. 로비 영웅 박스가 세로로 길다 (정사각형으로) | 사용자 판정 |

## C. 클라

| # | 할 일 | 완료 기준 |
|---|---|---|
| C-1 | 전투 중 영웅 모습, 공격 연출 (영웅별 무기 방식 차이를 화면에서도 보이게) | 영웅 5종이 다르게 보인다 |
| C-2 | 사운드, 햅틱 | 타격, 크리, 합성, 클리어 소리 |
| C-3 | 모바일 빌드(Android) · 세로 해상도 대응, 입력 시스템 정리 (지금 레거시 Input Manager) | 단말에서 한 판이 돈다 |

## W. 사용자 대기

| # | 무엇 |
|---|---|
| W-1 | 제목 (`아레나고` 유지 여부) |
| W-2 | 상대는 AI 로 한정 (멀티 제외)? |
| W-3 | 영웅 5종의 이름, 컨셉 (지금은 검투사, 궁수, 마법사, 수호자, 암살자 임시) |
