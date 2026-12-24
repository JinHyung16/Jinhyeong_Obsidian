---
분류: 기능
성격: 독스
tags:
  - devunreal
  - 기능
---

# 이름이 AActor 의 멤버와 겹친다

상위: [독스 - 맵 생성](독스%20-%20맵%20생성.md)

`Layers` 는 `AActor` 의 멤버다. 지역 배열에 그 이름을 쓰면 경고가 나고, 언리얼은 경고를 오류로 다룬다.

```
error C4458: declaration of 'Layers' hides class member
```
