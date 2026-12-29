---
층: 결정
tags: [계통/데이터, 계통/엘피스]
상태: 확정
갱신: 2026-11-24
결정일: 2026-09-23
---

# DB 컬럼 뜻과 단위

결론: DB 이름은 줄임말과 옛 함선 이름을 풀고, 시간, 개수, 켜짐, 거리는 뜻과 단위가 이름에 보이게 짓는다.

전투 공간 표를 `Arena` 접두로 묶던 안은 덮였다. 그 표들은 설정 표 나누기로 `CombatFieldConfigData`, `PickupData` 같은 기획 이름 표가 됐다. 덮은 낱장은 [[설정 표 나누기 기준]], 옛 이름은 [[CD DB 옛 이름]] 이다.

## 무엇을 정했나

| 규칙 | 예 |
|---|---|
| 시간은 `~Seconds` | `DurationSeconds`, `BandDelaySeconds` |
| 개수는 `~Count` | `TargetCount`, `JumpCount`, `BeamCount` |
| 켜고 끄는 값은 `~Enabled` | `ProjectileSweepEnabled`, `RetargetEnabled` |
| 거리, 길이는 `~Distance`, `~Length` | `TravelDistance`, `BackCutLength` |
| 숫자 꼬리(`0`, `1`, `01`)는 뜻으로 푼다 | `Start`, `Max`, `First`, `Second` |
| 옛 함선 이름 `Ship` 은 엘피스로 | `ElpisScale`, `CombatElpisStyleData`, `WeaponOriginType.Elpis` |
| 탄 자체의 크기, 길이는 `Projectile` | `ProjectileRadius`, `ProjectileLength` |
| 줄임말은 풀어 쓴다 | `Fx` 는 `Effect`, `Pad` 는 `Padding`, `Dist` 는 `Distance`, `Ult` 는 `Ultimate`, `W` 는 `Width` |
| enum 을 담는 판별 컬럼은 `<이름>Type` | `Chest` 는 `ChestType` |
| 같은 뜻 두 낱말은 하나로 | `Foe` 는 `Enemy` |
| 영어 어순으로 짓는다 | `StageBossFinal` 은 `StageFinalBoss` |
| 같은 폴더의 표는 접두를 맞춘다 | `NovaCoreData` 는 `CoreNovaData` |

값은 그대로고 enum 멤버는 순서를 둔 채 이름만 바꿨다. 줄임말은 `_DataExporter/내부/게이트/이름과enum검사.py` 가 잡는다. 생성 코드가 아닌 코드 안의 이름(요청 구조체의 `ShotLength`, `ShipSizeMultiplier`)은 바꾸지 않았다.

## 무엇을 버렸나

- `Shot` 을 전 표에서 `Projectile` 로 바꾸기. `ElpisAttackData.ShotCount` 처럼 한 번에 쏘는 발 수를 뜻하는 `Shot` 은 뜻이 맞다. 탄 자체의 크기, 길이를 뜻하던 엘피스 설정 표만 바꿨다.
- `ColorData.Color32` 바꾸기. 자료형과 같은 이름으로 읽히는 자리라 뺐다.
- 전투 공간 표의 접두를 `Stage` 로 정하기. `Stage` 는 이미 스테이지 번호(진행 단계)라는 뜻으로 `StageNumber`, `StageLevelType`, `GoldPerStage` 같은 컬럼에 쓰여 한 낱말에 뜻이 둘로 겹친다. 사용자가 처음 제안한 이름이었다.
- `Orb` 풀기. 줄임말 게이트가 보지만 구체라는 온전한 영어 단어라 두었다.
- 시트 이름이 31자를 넘는 표를 줄임말로 줄이기. 엑셀 시트 이름이 표 이름이라 한도가 걸리니 모양 이름으로 바꿔 줄임말 없이 한도 안에 들였다. [[발사 방식 보관과 이름]]

## 왜

사용자가 「DB 컬럼명들이 예전 컬럼명도 있고 이상한 것도 있는데, 보통 ProjectileRadius 이렇게 하지 않나」, 「컬럼 보고 지금 매칭이 안 되어서 작업이 안 됨」 이라고 했다. 컬럼 이름만 보고 무엇을 고치는 값인지 알아야 기획이 표를 직접 만진다.

라이브 뒤에는 표, 컬럼 이름을 바꾸는 비용이 커진다. 세이브 키가 이미 `int`(DB `Id`)라서 지금 바꿔도 세이브가 안 끊긴다. [[세이브 키 Id]]

## 뒤집으려면

엑셀 머리줄을 바꾸고 `데이터_내보내기.bat` 전수, Ctrl+G 를 돌린 뒤 컴파일 오류 자리를 고친다. 웨폰 메서드 표는 폴더 트리로 갈려 있어 같은 표의 파일 전부를 같이 바꾼다.

관련: [[DB 엘피스 이름]], [[CD 엑셀 시트]], [[CD 데이터 파이프라인]], [[키 컬럼 이름]]
