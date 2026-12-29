---
층: 방법
tags: [계통/액션스크립트]
상태: 확정
갱신: 2026-09-07
---

# CD 런타임이 없는 태그 막기

상위: [[CD 태그 어휘 원장]]

아직 런타임이 없는 태그는 읽는 자리에서 막는다.

태그 클래스에서 `Planned` 를 `true` 로 두면 읽는 자리에서 에러가 난다.

> 조용히 무시하지 않는다. 읽는 데 성공했는데 게임에서 안 도는 것이 최악이다.

같은 이유로 셋을 더 막는다. 블록이 안 쓰는 자식 태그(`[fire] ... [slot] 2`), 수정자 아닌 자리의 값 태그(`[count] [random] 2 5`), 바꿀 수 없는 대상(`[change nonsense]`).

## 남은 태그와 무엇에 걸려 있나

`[slot]` `[on attack]` `[skill]` `[id]` 넷이다.

| 태그 | 걸린 것 | 확인 |
|---|---|---|
| `[slot]` | 발사하는 프리팹에 장착 위치 소켓 배열(`Transform[]`)이 없다 | 프리팹 작업이라 아트와 함께 잡는다 ([[CD 프리팹 규약 판정 대상]]) |
| `[on attack]` `[skill]` | 개체가 스크립트에서 시전하는 스킬 개념이 없다 | 기획 사양이 먼저다 |
| `[id]` | 어느 표를 가리키는지 미정 | 결정이 필요하다 ([[CD 태그 스크립트 아직 안 정한 것]]) |

## 구현이 끝난 것

`[change]`, `[fix]`, `[random]`

값이 실릴 자리가 이미 있어서(`WeaponFireRequest.Dmg` 등) 끝까지 넣었다.

```
[fire] 'Shot' [change damage] 100 [fix life] 1400 [change size] [random] 10 20 [/fire]
```

- 바꿀 수 있는 대상은 다섯이다. `damage` `count` `speed` `size` `life`. 태그 클래스의 `TargetArray` 가 원장이고 대상마다 단위를 든다(`life` 는 ms, `speed` 는 px/s). `change` 는 언제나 퍼센트다.
- `[random]` 은 `<키>Max` 를 같이 싣고, 런타임이 발사할 때마다 `RandomUtil` 로 다시 뽑는다(재현 가능해야 하므로 `UnityEngine.Random` 을 쓰지 않는다. [[CD 수치와 계산]] 「수치 계층 규칙」).
