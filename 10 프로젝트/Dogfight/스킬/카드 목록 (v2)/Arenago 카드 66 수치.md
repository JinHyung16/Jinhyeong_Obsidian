---
분류: 스킬
게임: Arenago
tags:
  - Arenago
  - 스킬
---

# Arenago 카드 66 수치

상위: [[카드 목록 (v2)]]

인게임 카드 66장의 지금 값이다. 열은 `<프로젝트>/_DataExporter/GameData/SkillData.csv` 와 같다. 스탯과 피해는 %, 시간은 초다. `Tune` 은 [[Arenago 카드 자동 보정 규칙]] 으로 나온 위력 계수다.

| Id | Code | Name | Kind | Rank | Trigger | Count | Duration | AtkPwr | AtkSpd | Crit | Dodge | Damage | Once | Stun | Invuln | Fall | Revive | Tune | Carry | DebuffsOpponent | Tag | ExpectedTriggers | Desc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | SigBlade | 연속 베기 | Signature | Hero | Hit | 3 | 0 | 0 | 0 | 0 | 0 | 75 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | None |  | 타격 3회마다 연속 베기: 공격력 75% 추가 피해 |
| 2 | SigArrow | 관통 화살 | Signature | Hero | Hit | 2 | 0 | 0 | 0 | 0 | 0 | 52 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | None |  | 타격 2회마다 관통 화살: 공격력 52% 추가 피해 |
| 3 | SigFireball | 화염구 | Signature | Hero | Interval | 3 | 0 | 0 | 0 | 0 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | None |  | 3초마다 화염구: 공격력 100% 폭발 피해 |
| 4 | SigCounter | 반격 | Signature | Hero | BeHit | 3 | 0 | 0 | 0 | 0 | 0 | 72 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | None |  | 피격 3회마다 반격: 공격력 72% 피해 |
| 5 | SigStab | 급소 찌르기 | Signature | Hero | Crit | 1 | 0 | 0 | 0 | 0 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | None |  | 치명타마다 급소 찌르기: 공격력 100% 추가 피해 |
| 6 | Rat | 쥐 | Common | Normal | Passive | 0 | 0 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.241 | 0 | 0 | None |  | 상시 공격력 +15% |
| 7 | Rabbit | 토끼 | Common | Normal | RoundStart | 3 | -1 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.507 | 0 | 0 | Herbivore | 1 | 라운드 시작 3초 후 공격력 +9% (라운드 끝에 원복) |
| 8 | Mantis | 사마귀 | Common | Normal | Passive | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.558 | 0 | 0 | Arthropod |  | 상시 공격 속도 +10% |
| 9 | Deer | 사슴 | Common | Normal | Passive | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.513 | 0 | 0 | Herbivore |  | 상시 치명타 확률 +10% |
| 10 | Locusts | 메뚜기 | Common | Normal | RoundStart | 3 | -1 | 0 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.371 | 0 | 0 | Arthropod | 1 | 라운드 시작 3초 후 공격 속도 +18% (라운드 끝에 원복) |
| 11 | Armadillo | 아르마딜로 | Common | Normal | Passive | 0 | 0 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0.409 | 0 | 0 | None |  | 상시 회피율 +10% |
| 12 | Pig | 돼지 | Utility | Magic | RoundStart | 4 | -1 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.107 | 0 | 1 | Predator | 1 | 라운드 시작 4초 후 상대 공격 속도 -3% (라운드 끝에 원복) |
| 13 | Moose | 무스 | Utility | Magic | Crit | 1 | 0.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0.75 | 0 | 0 | 0 | 0.738 | 0 | 1 | Herbivore | 4 | 치명타마다 상대 0.75초 기절 |
| 14 | Toad | 두꺼비 | Common | Magic | Interval | 2 | 0 | 1.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.452 | 0 | 0 | Reptile | 9 | 2초마다 공격력 +1.56% (라운드 끝에 원복) |
| 15 | DungBeetle | 쇠똥구리 | Utility | Magic | RoundStart | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 1.309 | 0 | 1 | Arthropod | 1 | 라운드 시작 시 3초 무적 |
| 16 | Raccoon | 너구리 | Common | Magic | Crit | 1 | 0 | 3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.307 | 0 | 0 | Predator | 4 | 치명타마다 공격력 +3.5% (라운드 끝에 원복) |
| 17 | Sheep | 양 | Common | Magic | Interval | 2 | 0 | 0 | 1.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.815 | 0 | 0 | Herbivore | 9 | 2초마다 공격 속도 +1.56% (라운드 끝에 원복) |
| 18 | Boar | 멧돼지 | Common | Magic | RoundStart | 0 | 8 | 0 | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.113 | 0 | 0 | Predator | 1 | 라운드 시작 시 공격 속도 +21% (8초 동안) (라운드 끝에 원복) |
| 19 | LandTurtle | 육지거북 | Common | Magic | Hit | 4 | 0 | 0 | 0 | 0 | 2.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0.697 | 0 | 0 | Reptile | 5 | 타격 4회마다 회피율 +2.8% (라운드 끝에 원복) |
| 20 | Bear | 곰 | Common | Magic | Interval | 2 | 0 | 0 | 0 | 1.56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.779 | 0 | 0 | Predator | 9 | 2초마다 치명타 확률 +1.56% (라운드 끝에 원복) |
| 21 | Alpaca | 알파카 | Common | Hero | Hit | 4 | 0 | 0 | 0 | 3.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.918 | 0 | 0 | Herbivore | 5 | 타격 4회마다 치명타 확률 +3.6% (라운드 끝에 원복) |
| 22 | Cobra | 코브라 | Common | Hero | Hit | 4 | 0 | 0 | 3.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.513 | 0 | 0 | Reptile | 5 | 타격 4회마다 공격 속도 +3.6% (라운드 끝에 원복) |
| 23 | Spider | 거미 | Common | Hero | Defeat | 0 | 0 | 12.66 | 5.91 | 4.22 | 4.22 | 0 | 0 | 0 | 0 | 0 | 0 | 0.951 | 0 | 0 | Arthropod | 1 | 라운드 패배 시 다음 라운드 공격력 +13%, 공격 속도 +5.91%, 치명타 확률 +4.22%, 회피율 +4.22% (라운드 끝에 원복) |
| 24 | Lizard | 도마뱀 | Common | Hero | RoundStart | 0 | -1 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.687 | 0 | 0 | Reptile | 1 | 라운드 시작 시 공격 속도 +5% (라운드 끝에 원복) |
| 25 | Mandrel | 맨드릴 | Common | Hero | Hit | 4 | 0 | 3.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.311 | 0 | 0 | Predator | 5 | 타격 4회마다 공격력 +3.6% (라운드 끝에 원복) |
| 26 | Centipede | 지네 | Utility | Hero | FallNear | 7 | 3 | 50 | 50 | 50 | 50 | 0 | 0 | 0 | 0 | 0 | 1 | 0.149 | 0 | 0 | Arthropod | 1 | 낙하 직전 공격력 +50%, 공격 속도 +50%, 치명타 확률 +50%, 회피율 +50%, 낙하 대신 부활, 3초간 모든 능력치 대폭 상승 (라운드 끝에 원복) |
| 27 | Hyena | 하이에나 | Common | Hero | Crit | 1 | 0 | 0 | 4.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.464 | 0 | 0 | Predator | 4 | 치명타마다 공격 속도 +4.5% (라운드 끝에 원복) |
| 28 | Crocodile | 크로커다일 | Common | Hero | RoundStart | 0 | -1 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 1.904 | 0 | 0 | Reptile | 1 | 라운드 시작 시 회피율 +3% (라운드 끝에 원복) |
| 29 | Bighorn | 빅혼 | Utility | Hero | Interval | 2 | 0 | 0 | 0 | 0 | 1.6 | 0 | 0 | 0 | 0 | 0 | 0 | 8.223 | 0 | 1 | Herbivore | 9 | 2초마다 상대 회피율 -1.6% (라운드 끝에 원복) |
| 30 | Hippo | 하마 | Utility | Legend | LastTile | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 3.838 | 0 | 0 | Herbivore | 1 | 마지막 칸에 몰리면 3초 무적 |
| 31 | Scorpion | 전갈 | Common | Legend | Victory | 0 | 0 | 15 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1.254 | 1 | 0 | Arthropod | 1 | 라운드 승리 시 공격력 +15% (라운드당 1회, 라운드가 끝나도 유지) |
| 32 | Rhinoceros | 코뿔소 | Common | Legend | Hit | 12 | 0 | 3.75 | 3.75 | 3.75 | 3.75 | 0 | 1 | 0 | 0 | 0 | 0 | 0.256 | 1 | 0 | Herbivore | 1 | 타격 12회마다 공격력 +3.75%, 공격 속도 +3.75%, 치명타 확률 +3.75%, 회피율 +3.75% (라운드당 1회, 라운드가 끝나도 유지) |
| 33 | Mammoth | 매머드 | Common | Legend | PushedBack | 1 | 0 | 0 | 7.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.212 | 0 | 0 | Herbivore | 4 | 한 칸 밀릴 때마다 공격 속도 +7.5% (라운드 끝에 원복) |
| 34 | Diwolf | 다이어울프 | Common | Legend | Victory | 0 | 0 | 0 | 22.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.412 | 1 | 0 | Predator | 1 | 라운드 승리 시 공격 속도 +22% (라운드가 끝나도 유지) |
| 35 | Buffalo | 버팔로 | Common | Legend | Defeat | 0 | 0 | 0 | 0 | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.432 | 1 | 0 | Herbivore | 1 | 라운드 패배 시 다음 라운드 치명타 확률 +17% (라운드가 끝나도 유지) |
| 36 | AlpacaSpitting | 알파카의 침 | Utility | Normal | Interval | 6 | 8 | 0 | 0 | 0 | 0 | 133 | 0 | 0 | 0 | 0 | 0 | 0.461 | 0 | 1 | None | 3 | 6초마다 공격력 133% 추가 피해 |
| 37 | AntEgg | 개미의 알 | Common | Normal | Hit | 4 | 0 | 0.3 | 0.3 | 0.3 | 0.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0.355 | 1 | 0 | None | 5 | 타격 4회마다 공격력 +0.3%, 공격 속도 +0.3%, 치명타 확률 +0.3%, 회피율 +0.3% (라운드가 끝나도 유지) |
| 38 | BearBeard | 곰의 수염 | Utility | Normal | Crit | 1 | 1 | 0 | 0 | 0 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0.387 | 0 | 0 | None | 4 | 치명타마다 공격력 100% 추가 피해 |
| 39 | BlessingsOfNature | 자연의 축복 | Common | Normal | PushedForward | 0 | 0 | 0.57 | 0 | 0.57 | 0.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0.204 | 1 | 0 | None | 3.5 | 한 칸 밀 때마다 공격력 +0.57%, 치명타 확률 +0.57%, 회피율 +0.57% (라운드가 끝나도 유지) |
| 40 | Claw | 갈고리 발톱 | Common | Normal | Interval | 2 | 0 | 1.33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.501 | 0 | 0 | None | 9 | 2초마다 공격력 +1.33% (라운드 끝에 원복) |
| 41 | DeadlyPosionBag | 맹독 주머니 | Utility | Normal | BeHit | 4 | 0.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 0 | 0 | 0 | 1.07 | 0 | 1 | None | 5 | 피격 4회마다 상대 0.5초 기절 |
| 42 | DeadlyPosionSting | 맹독 가시 | Common | Normal | Passive | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.454 | 1 | 0 | None |  | 상시 공격력 +9% (라운드가 끝나도 유지) |
| 43 | DeathTotem | 죽음 토템 | Utility | Normal | Interval | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1.026 | 0 | 1 | None | 2.5 | 8초마다 상대 1초 기절 |
| 44 | DeerMeat | 사슴 고기 | Common | Normal | RoundStart | 0 | 12 | 0 | 0 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | 0 | 0 | None | 1 | 라운드 시작 시 치명타 확률 +18% (12초 동안) (라운드 끝에 원복) |
| 45 | DungBeetleTreasure | 쇠똥구리의 보물 | Utility | Normal | Hit | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5 | 0 | 0 | 0 | 0.991 | 0 | 1 | None | 5 | 타격 4회마다 상대 0.5초 기절 |
| 46 | FeatherCharm | 깃털 부적 | Common | Normal | RoundStart | 0 | 12 | 4.5 | 4.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.093 | 1 | 0 | None | 1 | 라운드 시작 시 공격력 +4.5%, 공격 속도 +4.5% (12초 동안) (라운드가 끝나도 유지) |
| 47 | GoldenApple | 황금 사과 | Common | Normal | Interval | 2 | 0 | 0 | 0.67 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.605 | 1 | 0 | None | 9 | 2초마다 공격 속도 +0.67% (라운드가 끝나도 유지) |
| 48 | HairOfAGolem | 골렘의 털 | Common | Normal | Interval | 2 | 0 | 0 | 0 | 0 | 0.67 | 0 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1 | 0 | None | 9 | 2초마다 회피율 +0.67% (라운드가 끝나도 유지) |
| 49 | HeartOfDiwolf | 다이어울프의 심장 | Common | Normal | RoundStart | 5 | -1 | 4.5 | 4.5 | 4.5 | 4.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0.314 | 0 | 0 | None | 1 | 라운드 시작 5초 후 공격력 +4.5%, 공격 속도 +4.5%, 치명타 확률 +4.5%, 회피율 +4.5% (라운드 끝에 원복) |
| 50 | IndomitableWill | 불굴의 의지 | Common | Normal | PushedBack | 0 | 0 | 0 | 0.57 | 0.57 | 0.57 | 0 | 0 | 0 | 0 | 0 | 0 | 0.212 | 1 | 0 | None | 3.5 | 한 칸 밀릴 때마다 공격 속도 +0.57%, 치명타 확률 +0.57%, 회피율 +0.57% (라운드가 끝나도 유지) |
| 51 | LeatherKnot | 가죽 매듭 | Common | Normal | Passive | 0 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0.457 | 1 | 0 | None |  | 상시 회피율 +9% (라운드가 끝나도 유지) |
| 52 | MousseHorn | 무스 뿔 | Common | Normal | Hit | 4 | 0 | 0 | 1.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.459 | 1 | 0 | None | 5 | 타격 4회마다 공격 속도 +1.2% (라운드가 끝나도 유지) |
| 53 | PoisonBranch | 독 나뭇가지 | Utility | Normal | Crit | 1 | 0 | 1.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.588 | 1 | 1 | None | 4 | 치명타마다 상대 공격력 -1.2% (라운드가 끝나도 유지) |
| 54 | RatToy | 쥐의 장난감 | Common | Normal | BeHit | 6 | 0 | 10 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0.432 | 0 | 0 | None | 1 | 피격 6회마다 공격력 +10%, 공격 속도 +2% (라운드당 1회, 라운드 끝에 원복) |
| 55 | RedJewels | 붉은 보석 | Common | Normal | Interval | 2 | 0 | 0 | 0 | 0.67 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.622 | 1 | 0 | None | 9 | 2초마다 치명타 확률 +0.67% (라운드가 끝나도 유지) |
| 56 | RoughShell | 거친 껍데기 | Utility | Normal | RoundStart | 0 | 12 | 0 | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.738 | 0 | 0 | None | 1 | 라운드 시작 시 공격 속도 +18% (12초 동안) (라운드 끝에 원복) |
| 57 | Silkworm | 실 고치 | Utility | Normal | Hit | 2 | 0 | 0.44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.958 | 1 | 1 | None | 11 | 타격 2회마다 상대 공격력 -0.44% (라운드가 끝나도 유지) |
| 58 | StingQueenBee | 여왕벌의 침 | Common | Normal | Hit | 2 | 0 | 0 | 0 | 0.55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.644 | 1 | 0 | None | 11 | 타격 2회마다 치명타 확률 +0.55% (라운드가 끝나도 유지) |
| 59 | StoneAmule | 돌 부적 | Common | Normal | PushedBack | 0 | 0 | 0.43 | 0.43 | 0.43 | 0.43 | 0 | 0 | 0 | 0 | 0 | 0 | 0.203 | 1 | 0 | None | 3.5 | 한 칸 밀릴 때마다 공격력 +0.43%, 공격 속도 +0.43%, 치명타 확률 +0.43%, 회피율 +0.43% (라운드가 끝나도 유지) |
| 60 | CockatriceFeathers | 코카트리스의 깃털 | Utility | Normal | Dodge | 1 | 0.5 | 0 | 0 | 0 | 0 | 200 | 0 | 0.5 | 0 | 0 | 0 | 0.197 | 0 | 0 | None | 2 | 회피할 때마다 공격력 200% 추가 피해, 상대 0.5초 기절 |
| 61 | FrogonEye | 프로곤의 눈 | Utility | Normal | Crit | 1 | 0 | 0 | 0 | 0 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0.355 | 0 | 0 | None | 4 | 치명타마다 공격력 100% 추가 피해 |
| 62 | HyenaLeather | 하이에나 가죽 | Utility | Normal | Hit | 4 | 0 | 0 | 0 | 0 | 0 | 80 | 0 | 0 | 0 | 0 | 0 | 0.369 | 0 | 0 | None | 5 | 타격 4회마다 공격력 80% 추가 피해 |
| 63 | SpiderTail | 거미의 꼬리 | Utility | Normal | BeHit | 4 | 0 | 0 | 0.6 | 0 | 0.36 | 0 | 0 | 0 | 0 | 0 | 0 | 1.456 | 1 | 1 | None | 5 | 피격 4회마다 상대 공격 속도 -0.6%, 상대 회피율 -0.36% (라운드가 끝나도 유지) |
| 64 | TotemDragonSculpture | 토템 드래곤 조각 | Utility | Normal | Interval | 3 | 0 | 0 | 0 | 0 | 0 | 67 | 0 | 0 | 0 | 0 | 0 | 0.352 | 0 | 0 | None | 6 | 3초마다 공격력 67% 추가 피해 |
| 65 | TokenPromise | 약속의 증표 | Common | Normal | BeHit | 2 | 0 | 0 | 1.09 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.797 | 0 | 0 | None | 11 | 피격 2회마다 공격 속도 +1.09% (라운드 끝에 원복) |
| 66 | WebOfThread | 거미줄 실타래 | Utility | Normal | BeHit | 4 | 0 | 1.92 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.323 | 0 | 1 | None | 5 | 피격 4회마다 상대 공격력 -1.92% (라운드 끝에 원복) |
