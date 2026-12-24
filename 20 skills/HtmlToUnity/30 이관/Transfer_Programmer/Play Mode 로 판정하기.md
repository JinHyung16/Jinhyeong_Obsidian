---
분류: 이관
성격: 방향
tags:
  - htmltounity
---

# Play Mode 로 판정하기

상위: [Transfer_Programmer](Transfer_Programmer.md)

## 요약

- 판정은 Play Mode 다. 정적 캡처로는 배선 대상 6종을 하나도 못 잡는다.

## 설계

```csharp
// 살아 움직이는 것들의 스프라이트 이름을 찍는다 — 같은 이름만 나오면 주입이 안 된 것이다
foreach (Transform t in entityRoot) Log(t.GetComponentInChildren<Image>().sprite.name);
```

- 버튼은 `EventSystem.RaycastAll` 첫 결과가 자기 자신인지 확인한다.
- 상태 전이(정지→재개, 접힘→펼침)는 실제로 눌러 콜백과 상태 변화를 본다.
- 데이터로 갈리는 아트는 데이터를 바꿔 그 자리에서 갈리는지 본다.
