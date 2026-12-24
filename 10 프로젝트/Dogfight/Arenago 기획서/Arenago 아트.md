---
분류: 기획서
게임: Arenago
tags:
  - Arenago
  - 기획
---

# Arenago 아트

상위: [[Arenago 기획서]]

## 사각형 규격 (임시 아트)

| 대상 | 규격 |
|---|---|
| 캐릭터 | 정사각형 몸통 + 작은 사각 머리. 플레이어 파랑, 상대 주황 |
| 칸 | 가로로 9개 사각형. 깃발 위치의 칸이 강조색 |
| 깃발 | 세로 가는 사각형 |
| 룬 아이콘 | 계급색 사각형 + 동물 이름 첫 글자 (일반 회색, 희귀 파랑, 영웅 보라, 전설 금) |
| 슬롯 | 계급색 가로 사각형. 발동 시 흰색 점등, 쿨은 채움 바 |
| 기준 해상도 | 1080×1920 (원작 540×960 의 2배) |

원작의 동물 일러스트는 이번에 쓰지 않고 사각형으로 간다.

## 이펙트: pixelfx

`<pixelfx>` 에 내려받았다. `node tools/render.mjs <분류>/<이름> --sheet` 으로 투명 PNG 시트 + Aseprite 형식 JSON 이 나온다. Unity 는 Aseprite 임포터로 읽는다. 팔레트(어두운 색 → 밝은 색 램프)를 바꿔 쓸 수 있다.

검증: `impacts/crit-hit` 한 개를 직접 내보내 28프레임 시트와 JSON 생성을 확인했다. Unity 연결도 측정했다: `Resources/Fx/` 의 시트를 `FxPlayer`(Aseprite JSON 을 직접 읽어 프레임 재생)가 읽어 치명타마다 상대 위치에 재생한다. 플레이 테스트에서 278회 재생, 캡처 `Logs/arenago_play_fx.png` 에서 확인(크기는 작게 보임). 치명타 외 이펙트는 아직 연결 전.

스킬 군별 매핑 (이름은 `src/fx/` 에 실제 있는 것):

| 이벤트 | 이펙트 |
|---|---|
| 치명타 | `impacts/crit-hit` + `ui/crit-number` |
| 일반 타격 | `impacts/hit-spark`, `ui/damage-number` |
| 연쇄 | `ui/combo-counter` |
| 라운드 시작 | `ui/countdown` |
| 상시, 주기 스탯 버프 | `status/haste`, `status/rage`, `holy/blessing` |
| 승리 캐리, 강화 | `ui/level-up` |
| 패배, 칸 밀림 | `ui/heart-lost`, `impacts/ground-slam` |
| 무적, 부활 | `holy/divine-shield`, `holy/resurrection` |
| 기절, 스턴 | `status/stunned` |
| 둔화, 거미줄 | `status/slowed`, `nature/root-snare` |
| 소환: 곰 | `melee/claw-swipe` |
| 소환: 코카트리스 돌진 | `moves/dash-strike` |
| 소환: 프로곤 물방울 | `water/water-orb` |
| 소환: 하이에나 바람 | `nature/tornado` |
| 소환: 토템 드래곤 | `fire/flamethrower` |
| 소환: 알파카 침 | `nature/acid-splash` |
| 죽음 토템 | `shadow/curse` |
| 낙하, 라운드 종료 | `ui/confetti`(승), `spawn/poof`(패) |
