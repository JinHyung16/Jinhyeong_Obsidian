---
층: 레퍼런스
tags: [계통/레퍼런스]
---

# Galaxiga 발사 공식 우리 함수로 옮기기

상위: [[Galaxiga 발사 공식]]

각도 함수는 `WeaponCalculator`, 발사는 `Weapons/Methods/WeaponMethod~`, 탄의 움직임은 이동 항(`MoveMotion`, 액션 스크립트 `move` 어휘)이다. 우리 각도는 라디안이다.

| Galaxiga 노드 | 우리 함수 | 다른 점 |
|---|---|---|
| 직선 | `WeaponMethodStraight` | 없음 |
| 조준 직선 | `WeaponMethodScript` 의 `AimMode` Nearest 나 Predict | Galaxiga 는 쏘기 시작할 때 한 번 겨누고 한 줄이 모두 같은 각이다. 목표도 플레이어 기체 쪽이라 우리 엘피스에서는 가장 가까운 적으로 바꾼다 |
| 적 유도 직선 | `WeaponMethodHoming` 이나 이동 항 `homing`(`HomingTurnRate`, `HomingRange`) | Galaxiga 는 무작위 적을 골라 초당 `homingAngleSpeed` 도까지 돈다. 우리 유도는 목표 선택 규칙을 `WeaponMethodHoming` 이 정한다 |
| Sirius 직선 | `WeaponMethodStraight` | 묶음 탄(낱 탄 여럿이 켜져 자라는 탄)은 탄 그림 몫이라 함수 대응이 없다 |
| N 갈래 | `StepAngle(중심, i, n, 사이각)`, 부채 폭으로 줄 때는 `FanAngle(중심, i, n, 사이각×(n−1))` | UBH 는 가운데부터 좌우 번갈아 번호를 매기고 우리는 왼쪽부터 매긴다. 나가는 각도 모음은 같다 |
| 추월 N 갈래 | `StepAngle` 로 한 줄을 만들고 줄마다 `Speed` 를 올려 발사 | 줄마다 속도가 `diffSpeed` 씩 늘어 뒤 줄이 따라잡는다. 우리에게 한 묶음 안에서 줄마다 속도를 올리는 인자는 없어 발사를 줄 단위로 나눠 부른다 |
| 나선, 회오리 | `SweepAngle(기준, t, 0, 회전 속도)` | UBH 는 발마다 일정 각을 더하고, 우리는 시간에 비례해 돈다. 발 간격이 일정하면 같다 |
| 다중 나선 | `RadialAngle(기준 + SweepAngle, j, 나선 수)` | 위와 같다. 나선 수가 둘 이상이면 UBH 는 나선마다 회전각을 나선 수만큼 더 받는 것이 우리와 다르다 |
| 다중 나선 부모형 | 위와 같다 | 부모 매임이 대응 함수가 없다. Theros 는 매임이 꺼져 있다고 읽었으므로 필요 없다 |
| 좌우 쓸기 | `SweepAngle(기준, t, 폭, 속도)` | 사인으로 오간다. 같다 |
| 사인파 탄 | 이동 항 `sine`(`SineAmplitude`, `SineFrequency`, `SinePhase`), 탄의 `Weave` | UBH 는 진행 각을 흔들고, 우리는 진행 방향 옆으로 위치를 민다. 값을 그대로 옮기지 말고 화면에서 맞춘다 |
| 사인파 N 갈래 무작위 | 사인파 탄에 `Jitter`, `ScatterAngle` 로 중심각과 사이각을 탄마다 뽑기 | 폭과 속도도 탄마다 뽑는다. 우리 사인파 항은 한 값을 받으므로 탄마다 다른 값을 넣어 부른다 |
| 무작위 | `ScatterAngle`, `ScatterSpeed` | 같다. 고르게 나눔은 칸 폭이 범위/4 라 UBH 쪽이 범위를 넘고 앞이 빽빽하니 우리는 칸 수 = 탄 수로 맞춘다 |
| 자식 평면 무작위 | `ScatterAngle`, `ScatterSpeed` | 기체에 잠깐 매였다 풀리는 부분은 대응이 없다. 쏜 직후 기체 속도를 따르게 하려면 별도 인자가 필요하다 |
| 무작위 나선 | `SweepAngle` 에 `ScatterAngle` 을 더한다 | 같다 |
| 원형 | `WeaponMethodRadial` | 같다. 구멍 원형은 구멍 범위의 탄 번호를 건너뛴다 |
| 휘어 모이기, 선회 | `WeaponMethodDiagonal` 의 휨(BendSeconds), `TurnToward`, 이동 항 `turn`(`TurnOmega`) | UBH 는 초당 각속도로 계속 돌고, 우리는 정한 시간 동안 목표 각까지 휜다. 계속 돌려면 `turn` 항을 쓴다 |
| 가속, 감속 | 이동 항 `linear`(`Speed`, `Acceleration`) | 최소, 최대 속도로 자르는 인자는 없다. 가속이 음수면 감속하다 되돌아온다 |
| 정한 시각에 멈췄다 다시 | 이동 항 `at distance`, `stage` 로 갈아타기 | 속도 0 으로 멈췄다 재개하는 항이 없다. 감속과 갈아타기로 근사한다 |
| 쫓는 미사일 | `WeaponMethodHoming` | 유도는 지연 뒤 5초 동안 하고 끝나면 직진한다. 각속도는 sin(목표까지 각) × 회전 속도라 뒤쪽 목표는 못 돈다 |
| 광선 | `WeaponMethodBeamHold`, `WeaponMethodLockBeam` | 없음 |
| 번개 | `WeaponMethodChain` | Galaxiga 는 거리 오름차순 목표로 켜짐과 꺼짐을 반복하고, 우리는 처음 맞은 적에서 둘레 적으로 번개 줄을 낸다 |
| 드론, 타원 궤도 | 이동 항 `orbit`(`OrbitRadius`, `OrbitAngularSpeed`, `OrbitRadiusY`) | 우리 궤도는 중심이 시작 자리에 고정이고 몸이 접선을 보는 것은 직접 맞춘다 |
| 경로 탄 | 이동 항 `path`(`PathId`, `PathSpeed`, `PathMirror`) | Galaxiga 는 한 바퀴 시간을 정하고 속도가 경로 길이에 따라 달라진다. 우리는 속도를 정한다 |
| 갈라지기, 날아가며 낳기 | `WeaponMethodScript` 의 `OnDeathWeaponCode`, `CarryWeaponCode` 와 `CarryInterval` | 같다. 갈라질 때 자식 묶음의 각은 부모 진행각 기준이다 |
