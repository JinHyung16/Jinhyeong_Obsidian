---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-15
---

# CD 엑셀 시트 컨벤션

상위: [[CD 데이터 파이프라인]]

- 컬럼명은 PascalCase, 줄임말, 약어 금지. `JointRMul` 이 아니라 `JointRadiusMultiplier` 다. (`Cd`→`Cooldown`, `Dmg`→`Damage`, `Dps`→`DamagePerSecond`, `R`→`Radius`, `Mul/Mult`→`Multiplier`, `Frac`→`Fraction`, `Spd`→`Speed`, `Sec`→`Seconds`)
- 소수가 될 수 있는 값은 `float` 이다. 반지름, 속도, 배율, 비율, 시간은 `int` 로 잡지 않는다. `double` 은 누적 가중 추첨에 들어가는 컬럼에만 쓴다. 그건 [[CD 수치와 계산]] 「수치 계층 규칙」 이 float 를 금지한 자리다(`AugmentGradeWeightData.Weight`, `CoreGachaLevelRateData.Rate`). 저장 자료형과 계산 자료형은 다른 얘기다. 계산은 여전히 double 로 한다.
- 키 컬럼은 `Id`(`int!`)이고 사람이 적은 값이다. 1부터의 순번이 기본이다(0부터 시작하는 표도 있다, `GrowthStarData`). 익스포터는 `Id` 를 다시 매기지 않는다. 비거나 겹치면 내보내기가 통째로 실패한다. 순번이 필요 없고 키 어휘가 따로 있는 표(`ConstantData` 의 `ConstantKey : ConstantType`)는 `Id` 를 빼고, 그러면 첫 컬럼이 키가 된다(`class_generator.js` 의 `findKeyColumn`: `Id` 가 있으면 `Id`, 없으면 첫 컬럼).
- 필수 컬럼은 자료형 뒤에 `!` 를 붙인다(`int!`, `float!`, `string!`). 비어 있으면 `데이터_내보내기.bat` 이 에러와 함께 누락 문구를 띄운다.
- 배열 자료형은 `기본자료형 + Array`(`intArray`, `floatArray`, `stringArray`, `<enum명>Array`), 쉼표 구분 셀만 허용한다. enum 배열은 요소마다 멤버 검사를 태우고 C# 에 `그enum[]` 로 나온다. `stringArray|` 같은 구분자 붙인 표기는 잘못된 표기다.
- enum 컬럼은 먼저 enum 정의 파일에 enum 을 추가하고([[CD Enum 컨벤션]]), 테이블 컬럼의 자료형에 그 enum 이름을 그대로 적는다.
- 키 컬럼 이름은 「무엇과 연결되는지」를 말해야 한다. 갈 곳은 셋뿐이다.

  | 그 값이 무엇이냐 | 컬럼 | 예 |
  |---|---|---|
  | 다른 표의 행을 가리킨다 | `<대상>Id : int` | `EnemyData.AttackId`, `StageData.JoinElpisId`, `StageData.LegionBossId` |
  | 판별 어휘다 (표가 아니라 종류) | `<이름>Type : <Enum>!` | `ElpisData.ElementType`, `EquipmentData.EquipmentPartType`, `ElpisData.UltimateType` |
  | 파일, 주소를 가리킨다 | `~Path` | `ElpisData.PrefabPath`, `SkillData.MethodPath`, `SkillData.VisualPath` |

  - `~Path` FK 는 문자열이라 어긋나도 로드가 통과한다. 컨테이너 `Validate` 로 전수를 잰다.
  - 표가 아니라 어휘를 가리키는 컬럼에 `~Code` 를 쓰지 않는다. 대상 표가 없으면 그건 FK 가 아니라 판별 어휘이므로 enum 이다.
  - C# 필드, 경로에 묶인 문자열은 이름이 그 사실을 말해야 하고, 컨테이너가 `Validate` 로 전수 검사해야 한다. 옛 능력치 표의 `Code` 가 실은 C# 필드명을 리플렉션으로 찾는 키였고, 필드가 개명된 뒤 그 표시 행이 에러 없이 사라졌다. 값이 경로면 컬럼명도 `~Path` 다.
  - 세이브 키는 `int`(DB `Id`)라서 어휘 값을 바꿔도 세이브가 안 끊긴다. [[세이브 키 Id]], [[CD 세이브]]
  - 아트 주소는 어휘와 갈라 든다. `ElpisData.ElementType`(enum)과 아트 경로가 따로다. 한 컬럼이 둘을 겸하면 그 컬럼을 고친 순간 그림이 전부 안 붙는다.

## 구성은 위가 가진다

말단은 키를 들지 않는다. 파일과 폴더 깊이가 신원이 되는 규칙은 [[CD 엑셀 파일 깊이와 시트]] 가 든다.

- 신원은 익스포터가 병합할 때 출처로 실어 준다(JSON 의 `FilePath`, `FolderPath`, 생성 클래스에 프로퍼티 자동 추가). 사람이 적을 값을 대신 채우는 자동주입이 아니라 파이프라인 소관 병합 메타다. 엑셀에 `FilePath`/`FolderPath` 같은 신원 컬럼을 만들지 않는다.
- 연결(구성)은 상위가 `~Path` 참조로 가리키고, 그 값은 사람이 직접 적는다. 말단 파일은 순수 파라미터 시트다. 참조도 신원도 들지 않는다.
- 폴더명, 파일명은 ASCII 영문이다(경로가 키라서 익스포터가 비ASCII 를 막는다). 번호 접두 `01_` 은 경로값에서 뗀다.
- 어느 표에 들어갈지는 xlsx 의 시트명이 정한다. `Weapon/Method/Skill/FrostBreath.xlsx` 의 시트명이 `WeaponMethodLobData` 라서 그 행이 Lob 표로 가고, 그게 곧 핸들러 `WeaponMethodLob` 이다. 「어느 핸들러냐」 마스터 표가 따로 필요 없는 이유다.
- 병합 순서는 정렬하지 않는다. 폴더 트리 순회 순서(`01_`, `02_` 접두 순)가 곧 표의 순서다.

## 기준형

DB 폴더 트리가 곧 게임 구조다.

| 층 | 표 | 사람이 적는 참조 |
|---|---|---|
| 허브 | `SkillData` (스킬 하나가 한 행) | `MethodPath`, `VisualPath` |
| 말단 | `Weapon/Method`, `Weapon/Visual` 파일들 (`WeaponMethod…Data`, `WeaponVisualData`) | 없음 (파라미터만) |
| 허브 | `EnemyData` (적 하나 = 한 행) | `StatEnemyType`, `AttackId`, `PrefabPath` |
| 말단 | `EnemyStatData`(수치), `EnemyAttackData` | 없음 (파라미터만) |
| 허브 | `StagePhaseData` (스테이지, 단계 한 줄) | `StageId`, `PhaseType`, `EntryType`, `FormationType` |
| 말단 | `StagePhaseEnemyWeightData` (그 단계에 나올 적 종류의 비중) | `StagePhaseId` |

- 새 스킬 = `SkillData` 한 줄이 `MethodPath`, `VisualPath` 를 든다. 엘피스 기본 공격은 `ElpisAttackData` 한 줄이 같은 둘을 든다. 무기 하나가 단위다. 코드 파일 단위로 표를 묶지 않는다.
- 스테이지에 적이 어떻게 나오나는 표가 정한다. `StagePhaseData` 가 단계마다 들어오는 방식과 대형을, `StagePhaseEnemyWeightData` 가 적 종류의 비중을, 적 표의 `MoveType` 이 움직임 갈래를 든다. 스테이지, 적 스크립트는 없다([[적 진입 방향]], [[적 움직임 갈래]]).
- 스테이지 수도 단계 수도 행이 정한다. `StageMax` 같은 상수 컬럼을 다시 만들지 않는다.
- 새 적 = `EnemyData` 한 줄. 정예, 보스 판정은 `RankType`(`EnemyRankType`) 컬럼이다. 적 종류를 컬럼으로 든 표를 새로 만들지 않는다(`DroneWeight`, `FastWeight` …). `StagePhaseEnemyWeightData` 처럼 `EnemyType`, `Weight` 1:N 행으로 편다. 적이 늘 때 컬럼이 늘면 안 된다.
- 런타임 요청, 엔티티도 경로를 든다(`WeaponFireRequest.MethodPath`, `MethodBolt.VisualPath`).
- 아트 주소도 경로다. `IconCode` 가 아니라 `IconPath`, `아틀라스/스프라이트` 를 다 적는다(`SkillIcon/ui_skill_gaze_beam`).
