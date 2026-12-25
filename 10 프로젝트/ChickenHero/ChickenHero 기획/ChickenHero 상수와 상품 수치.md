# ChickenHero 상수와 상품 수치

상위: [[ChickenHero 데이터]]

`../도구/stages.py` 가 만드는 값이고 2026-12-25 의 `<프로젝트>/GameData_Seed` 와 같다. 정본은 Drive 시트다.

## 상수

| 상수 | 값 | 뜻 |
|---|---|---|
| MaxLevel | 30 | 농장 강화 최대 레벨 |
| UpgradeCost | 60 | 강화 비용 = 값 x 레벨^2 |
| OfflineCapMinutes | 480 | 자동 수입 상한(분) |
| EnemyHp | 11 | 1웨이브 적 체력 |
| EnemyHpGrowth | 1.55 | 웨이브당 체력 배율 |
| BossHpMultiplier | 16.0 | 보스 체력 배율 |
| StaminaMax | 30 | 행동력 최대 |
| StaminaPerBattle | 5 | 출격 비용 |
| StaminaRegenSeconds | 360 | 행동력 1 회복 시간(초) |
| StaminaGoldAmount | 10 | 골드로 충전하는 행동력 |
| StaminaGoldCost | 200 | 충전 가격(골드) |
| AdGoldPerStage | 50 | 광고 골드 = 값 x 열린 스테이지 |
| AdGoldDaily | 10 | 광고 골드 하루 횟수 |
| AdStaminaAmount | 10 | 광고 행동력 회복량 |
| AdStaminaDaily | 5 | 광고 행동력 하루 횟수 |
| AdDoubleDaily | 10 | 결과 광고 골드 2배 하루 횟수 |
| AdBlessDaily | 5 | 번개의 축복 광고 하루 횟수 |
| BlessDamage | 0.3 | 번개의 축복 공격력 증가율 |
| StartCards | 2 | 전투 시작 때 고르는 카드 수 |
| ComebackPerLoss | 0.1 | 같은 스테이지에서 질 때마다 줄어드는 적 체력 |
| ComebackMax | 0.5 | 줄어드는 적 체력 상한 |

## 상품

| Id | 상품 | 소모성 | 골드 배수 | 행동력 | 강화권 | 코어 | 코어 등급 |
|---|---|---|---|---|---|---|---|
| 1 | 광고 제거 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 골드 주머니 | 1 | 30 | 0 | 0 | 0 | 0 |
| 3 | 번개 음료 | 1 | 0 | 60 | 0 | 0 | 0 |
| 4 | 강화권 묶음 | 1 | 0 | 0 | 10 | 0 | 0 |
| 5 | 코어 상자 | 1 | 0 | 0 | 0 | 1 | 3 |
