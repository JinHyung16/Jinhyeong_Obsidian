---
층: 레퍼런스
tags: [계통/레퍼런스]
---

# Galaxiga 보스 탄막 공격 순서

상위: [[Galaxiga 보스 탄막]]

- U.C.O 는 [[Galaxiga 보스 탄막 UCO 와 Ultimate UCO]] 표대로 공격 하나를 정해진 초만큼 쓰고 정해진 초만큼 쉰다. 다음 공격을 고르는 코드는 `AttackRandom`, `AttackTurn`, `RandomListID` 이름만 읽힌다.
- 나머지 보스는 순서가 코드에 있다. 공통 부모 `BaseActionBoss` 와 보스마다 `RandomSkill`, `RandomListID` 메서드가 있다. 무작위로 고르는 이름이지만 본문은 못 읽었다.
- 공격 하나가 쏘는 순서는 프리팹 값으로 읽힌다(`UbhShotCtrl` 목록). 대개 0~1초 간격으로 2~5개를 잇는다.
- 보스는 쉬는 동안에도 늘 떠다닌다. 범위는 x ±1.3~3, y 1~6 이고 1~2.4초마다 새 자리로 미끄러진다.
