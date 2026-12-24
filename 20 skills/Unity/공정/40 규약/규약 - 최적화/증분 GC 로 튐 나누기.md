---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# 증분 GC 로 튐 나누기

상위: [규약 - 최적화](규약%20-%20최적화.md)

유니티의 기본 GC 는 증분 방식이다. 한 번에 멈추던 일을 여러 프레임에 나눈다.

- 총량은 줄지 않는다. 할당을 줄이는 일([처음부터 넣는 최적화 넷](처음부터%20넣는%20최적화%20넷.md))을 대신하지 못한다.
- `Player Settings` 의 `Use Incremental GC` 가 켜져 있는지만 확인한다. Mono 와 IL2CPP 에서 기본값이다.
- Web 과 CoreCLR 에는 이 방식이 없다. 웹 빌드가 목표면 할당을 더 엄하게 본다.
- 로딩 화면처럼 멈춰도 되는 때에는 `System.GC.Collect()` 를 직접 불러 비워 둔다.

## 출처

확인 2026-12-20. https://docs.unity3d.com/Manual/performance-incremental-garbage-collection.html
