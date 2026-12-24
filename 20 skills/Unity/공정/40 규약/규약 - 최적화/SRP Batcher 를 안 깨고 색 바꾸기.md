---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# SRP Batcher 를 안 깨고 색 바꾸기

상위: [규약 - 최적화](규약%20-%20최적화.md)

개체마다 색이나 번쩍임 값 하나만 다르게 줄 때 고르는 표다. `MaterialPropertyBlock` 은 어느 파이프라인에서나 좋은 답이 아니다. URP 에서 이것을 붙인 렌더러는 SRP Batcher 에서 빠진다.

| 상황 | 쓰는 것 |
|---|---|
| 스프라이트의 색만 바꾼다 | `SpriteRenderer.color`. 정점색이라 배치가 유지된다 |
| 셰이더 속성을 바꾼다, Built-in | `MaterialPropertyBlock` |
| 셰이더 속성을 바꾼다, URP, 종류가 몇 개로 정해져 있다 | 종류마다 머티리얼 하나를 만들어 같이 쓴다. SRP Batcher 는 머티리얼이 달라도 셰이더 변형이 같으면 묶는다 |
| 셰이더 속성을 바꾼다, URP, 짧은 순간 몇 개만 다르다 | `MaterialPropertyBlock` 을 쓰고 끝나면 `SetPropertyBlock(null)` 로 뗀다 |
| 똑같은 메시가 아주 많다 | GPU 인스턴싱. SRP Batcher 와 같이 쓰지 못한다 |

- 쓰는 파이프라인과 2D 렌더러에서 실제로 배치가 깨지는지는 프레임 디버거로 본다. 빠진 이유가 거기에 적힌다.
- 바꿔야 할 값이 0~1 하나면 정점색의 남는 채널에 실어 보낼 수 있다. 셰이더가 그 채널을 읽어야 한다.

## 출처

확인 2026-12-20.

- `MaterialPropertyBlock` 을 붙이면 SRP Batcher 에서 빠진다: https://docs.unity3d.com/Manual/SRPBatcher-Incompatible.html
- 스프라이트에서 겪은 이야기: https://discussions.unity.com/t/srp-batcher-spriterenderer/918871
- Unity 6 에서 속성을 움직이는 방법 논의: https://discussions.unity.com/t/whats-the-best-way-to-animate-material-properties-in-unity-6/1541681
