---
층: 결정
tags: [계통/세이브, 계통/데이터]
상태: 확정
갱신: 2026-11-24
결정일: 2026-08-31
---

# 세이브 키 Id

결론: 세이브 키는 DB 정수 Id 나 enum 이고, 어휘 문자열을 키로 쓰지 않는다.

## 무엇을 정했나

세이브의 키는 DB `Id`(`int`)나 enum 이다(`IdElpisLevelDict`, `IdPackagePurchaseDict`, `GachaTypeGachaPityDict`). 옛 문자열 키가 든 세이브는 `SaveManager.UpgradeLegacyUnlockKeys` 가 읽기 전에 치환하고, 읽는 모양이 바뀌면 `SaveData.Version` 을 올려 문턱으로 쓴다. Newtonsoft 는 세이브의 옛 문자열도 enum 이름으로 읽는다. 필드 이름을 바꿔도 JSON 키는 `[JsonProperty("옛 이름")]` 으로 지킨다. 방법은 [[CD 세이브]] 가 든다.

## 무엇을 버렸나

어휘 문자열을 세이브 키로 쓰는 방식.

## 왜

어휘 값을 바꿔도 세이브가 안 끊긴다. 그래서 「세이브 키라 못 바꾼다」가 더 이상 개명을 막는 이유가 못 된다. 이 결정이 [[키 컬럼 이름|Code 컬럼 폐기]]와 enum 전환을 가능하게 했다.

## 뒤집으려면

되돌릴 이유가 없다. 되돌리면 개명이 다시 막힌다.

관련: [[CD 데이터 파이프라인]] 「CLAUDE.md 에서 옮긴 규칙과 근거」
