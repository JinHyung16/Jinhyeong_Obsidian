---
층: 결정
tags: [계통/프리팹, 계통/UI]
상태: 확정
결정일: 2026-10-19
갱신: 2026-11-24
---

# 옮기는 HUD 앵커

결론: 사용자가 끌어 옮기는 HUD 는 앵커와 피벗에 같은 비율을 넣어 그 비율을 설정에 저장하고, 픽셀은 계산하지 않는다.

덮인 부분: 전투 중 버튼을 바로 끌어 옮기는 것과 필살기 버튼 셋. 지금은 필살기 칸이 엘피스 필살기 하나(`CombatSkillType.ElpisUltimate`)이고, 끌기는 전투 화면이 아니라 필살기 위치 창(`UltimatePositionWindow`)이 받는다. 비율을 앵커와 피벗에 같게 넣어 저장하는 줄기는 그대로다.

## 무엇을 정했나

- 끌기를 받는 컴포넌트(`UltimatePositionButtonComponent`, `IBeginDragHandler`, `IDragHandler`, `IEndDragHandler`)가 손가락 위치를 부모 안 비율(0~1)로 바꿔 `anchorMin`, `anchorMax`, `pivot` 에 같은 값을 넣는다. `anchoredPosition` 은 프리팹의 0 그대로다.
- 필살기 위치 창에서 저장하면 그 비율이 설정(`GameSettings.SkillPositionList`, 저장 키 `SkillPositions`)에 필살기 종류마다 X, Y 로 남는다. 다음 판부터 전투 창이 그 자리에 칸을 놓는다(`ActiveSkillComponent.Place`).
- 저장된 자리가 없으면 `UltimateLayoutStyleData` 의 왼손, 오른손 기본 비율을 쓴다.

## 무엇을 버렸나

- 설정 창 슬라이더로 가로, 세로 비율 고르기(2026-10-19 판). 버튼이 셋이 되자 줄이 여섯으로 늘었고, 사용자가 슬라이더보다 화면에서 바로 옮기는 편이 낫다고 했다.
- 프리팹 기본 자리에 픽셀 오프셋을 더하기. `anchoredPosition` 계산이라 [[CD 프리팹 규약]] 에 걸리고 화면 비율마다 끝이 넘친다.

## 왜

사용자가 고르는 자리는 프리팹이 미리 가질 수 없다. 비율 앵커는 해상도와 SafeArea 를 따라가고 픽셀 숫자가 코드에 안 생긴다. 피벗이 앵커와 같아 어느 비율에서도 버튼이 화면 밖으로 안 나간다.

## 뒤집으려면

HUD 가 화면 가장자리에서 일정한 거리를 지켜야 하는 요구가 생기면 비율 대신 가장자리 기준 거리를 저장한다.

관련: [[CD 원칙]], [[CD 프리팹 규약]]
