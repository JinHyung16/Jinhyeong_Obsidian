---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-05
---

# CD 라벨 배지와 강화 배지

상위: [[CD 공통 프리팹 재사용]]

글자 하나를 판 위에 얹어 「이것이 무엇인지」 짧게 붙이는 표식은 `Common/LabelBadge` 한 장이다. 스테이지 선택 제목 옆 난이도(「쉬움」)와 스테이지 행의 「BOSS」가 이것이다.

```
LabelBadge   LabelBadgeComponent, HorizontalLayoutGroup(좌우 패딩 14), ContentSizeFitter(가로 글자 폭)
├ BG         Image ui_rectangle_bg_01, Sliced, 채움색
├ Frame      Image ui_rectangle_frame_01, Sliced, 테두리색
└ Label      TMP_Common, 자동 크기
```

| 쓰는 법 | 어떻게 |
|---|---|
| 색과 글자가 정해져 있다 | 인스턴스에서 `BG`, `Frame`, `Label` 색을 바꾸고 `Label` 에 `LocalizeText` 를 붙인다. 코드는 안 부른다 (`BOSS`: 금빛 채움, 검정 글자) |
| 글자와 색이 데이터로 갈린다 | `LabelBadgeComponent.SetLabel(text, color)` 를 부른다. 글자색이 그 색이 되고 테두리는 같은 색을 반투명으로 받는다 (난이도) |
| 다른 글자 뒤에 붙는다 | 두 칸을 `HorizontalLayoutGroup`(`childControlWidth` 켬, `childForceExpand` 끔) 줄로 묶어 배지가 앞 글자 폭을 따라오게 한다. 줄 안에 든 배지는 인스턴스에서 `ContentSizeFitter` 를 끈다 |

스킬을 세게 하는 카드에는 `Common/UpgradeBadge` 를 아이콘 오른쪽 아래에 붙인다. 흰 원판과 검정 테두리 안에 초록 화살촉(`ColorData.Green` 값, `ui_icon_next` 를 90도 돌려 꼭짓점이 위를 향하게)이 앉는다. 화살촉이 초록이고 판은 흰색이다. 거꾸로 초록 판에 흰 화살촉으로 두지 않는다(사용자 지적). 증강마다 아이콘을 새로 그리지 않고 「그 스킬 그림 + 강화 표시」로 읽게 하려는 것이다. 붙이는 자리는 레벨업 카드 `AugmentCardComponent`(아이콘 116 에 배지 44)와 일시정지, 빌드 아이콘 `AugmentIconComponent`(아이콘 52 에 배지 24)이고, 배지는 `UpgradeBadgeComponent.SetLevel(n)` 하나로 켜고 화살촉 n 개(1 ~ 4)를 보인다. 화살촉은 배지 크기에 대한 앵커 비율로 놓여 있어 배지 크기만 바꾸면 따라온다. 엔트리의 `UpgradeLevel` 이 n 이고 0 이면 배지를 끈다. 스킬, 각성 카드는 스킬 표의 그림을, 나머지 증강은 `AugmentCardData.IconPath` 를 쓴다(`AugmentData.CardIconPath` 가 고른다). 용의 몸 칸 `AugmentSlotComponent` 에도 같은 배지가 붙는다.
