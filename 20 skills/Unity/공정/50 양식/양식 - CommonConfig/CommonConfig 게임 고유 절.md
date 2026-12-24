---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# CommonConfig 게임 고유 절

상위: [양식 - CommonConfig](양식%20-%20CommonConfig.md)

자유, 단 규칙 둘.

1. 절 하나 = 시스템 하나 (`Player` `Enemy` `Skill` `Spawner` `Run` …). 시스템 폴더 이름과 같게.
2. 데이터로 갈 값은 여기 두지 않는 것이 기본이다. 적 HP, 스킬 계수, 라운드 곡선은 `_DataExporter/GameData/` 다.
   여기는 시스템의 상수(예열 수, 자석 반경, 피격 무적)만. 콘텐츠를 늘릴 때 이 파일이 바뀌면 그 값은 잘못 온 것이다.
