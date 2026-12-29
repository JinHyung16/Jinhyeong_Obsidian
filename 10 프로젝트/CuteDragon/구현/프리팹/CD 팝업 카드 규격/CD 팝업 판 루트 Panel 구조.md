---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-04
---

# CD 팝업 판 루트 Panel 구조

상위: [[CD 팝업 카드 규격]]

판 루트는 `Panel` 이고 채움과 틀은 그 자식이다.

`Card`, `Box` 를 쓰지 않는다. 판의 이름은 `Panel` 하나다. 테두리는 `Frame` 이다. `Border`, `CardBorder`, `HudLine` 을 쓰지 않는다. 판이든 단추든 뱃지든 예외가 없다. 얇은 선 하나를 한 변에만 긋는 것은 테두리가 아니라 `EdgeTop`, `EdgeBottom` 이고 별개 어휘다.

BG + Frame 을 쓸 거면 판 루트가 `Image` 를 들지 않는다. 루트에 `Image` 를 붙이고 `CardBorder` 자식을 따로 두는 모양이 틀린 것이다.

```
Panel        컴포넌트 0, 빈 GameObject
├ BG      ui_rectangle_bg_01, 채움, raycast on     ← 먼저 (아래에 깔린다)
└ Frame   ui_rectangle_frame_01, 테두리, raycast off ← 나중 (위에 얹힌다)
```

순서가 곧 그리기 순서다. `BG` 가 형제 목록에서 먼저여야 테두리가 채움 위에 온다.

옮기는 법. 부모 그래픽은 모든 자식 아래에 그려진다. 그래서 루트의 `Image` 를 첫 자식으로 내리면 그리기 순서가 그대로다. 루트에 남는 `CanvasRenderer` 도 같이 걷는다. 판 루트에 `LayoutGroup` 이 붙어 있으면 새 `BG` 가 줄에 끼므로 형제 `Frame` 과 같이 `LayoutElement.ignoreLayout = true` 를 붙인다.

필드 이름도 같이 간다. 직렬화 키가 필드 이름이라 `_border`, `_cardBorder` 가 아니라 `_frame`, `_badgeBorder` 가 아니라 `_badgeFrame` 이다. `.cs` 와 프리팹 YAML 의 `_border:` 키를 같은 회차에 함께 바꾼다. `.cs` 만 고치면 프리팹 참조가 조용히 `null` 이 된다. 컴파일은 통과하고 콘솔도 조용해서 그 화면을 열어야 드러난다. 바꾼 뒤 `SerializedObject` 로 전수를 훑어 `null` 0 을 확인한다. 필드를 지웠는데 프리팹에 남은 키는 유니티가 무시하니 눈에 띄면 그냥 지운다.
