---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-04
---

# CD 팝업 한 장 쪼개기

상위: [[CD 팝업 카드 규격]]

고정 틀, 늘어나는 글자, 반복 박스

팝업은 창보다 작지만 자르는 방식은 같다. 카드 안을 위치 밴드로 먼저 자르고, 안에서 같은 껍데기가 두 번 이상 나오는 것만 컴포넌트 프리팹으로 뺀다. 한 번만 나오는 줄은 그냥 자식 TMP 다.

```
XxxPopup           Canvas + CanvasScaler + GraphicRaycaster + XxxPopup.cs
├ Dim              UI/Common/DimUI 중첩 인스턴스
└ Panel            카드. 크기는 프리팹에 적혀 있다
   ├ BG            채움
   ├ Frame         틀
   ├ Top           아이콘 + Title + Subtitle
   ├ Middle        본문 밴드, 낱개 줄과 컴포넌트 인스턴스
   ├ ButtonRow     버튼 줄 (HorizontalLayoutGroup)
   └ CloseButton   카드 오른쪽 위 모서리
```
