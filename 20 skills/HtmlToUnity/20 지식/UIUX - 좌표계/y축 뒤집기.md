---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# y축 뒤집기

상위: [UIUX - 좌표계](UIUX%20-%20좌표계.md)

## 요약

- y축이 반대다.
- 캔버스는 아래가 +y, UGUI 는 위가 +y 다.

## 설계

```js
shipY = winH * 0.84          // 원본
```
```csharp
ship.y = area.height * 0.16  // 유니티
```

원본 `shipY - 18` 은 유니티에서 `+18` 이다.
