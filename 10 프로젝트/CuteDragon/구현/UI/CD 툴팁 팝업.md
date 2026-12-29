---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-09-17
---

# 툴팁 팝업

상위: [[CD UI 프레임워크]], 카테고리: UI

## 요약

툴팁은 누른 지점에서 열리고 `SafeArea` 밖으로 안 나간다.

계통은 `TooltipPopup` 하나다. 보상 말풍선 `RewardBubblePopup` 은 다른 계통이라 섞지 않는다.

## 규칙

| 등급 | 규칙 | 근거 |
|---|---|---|
| ! | 툴팁 계통은 `TooltipPopup` 하나다. `RewardBubblePopup` 과 섞지 않는다 | 자리도 수명도 다르다 |
| ! | 누른 지점은 부르는 쪽이 인자로 넘긴다. 창 안에서 `Input.mousePosition` 을 읽지 않는다 | 클릭이 아닌 경로로 열면 엉뚱한 자리에 조용히 뜬다 |
| ! | 자리를 보정하기 전에 `LayoutRebuilder.ForceRebuildLayoutImmediate` 를 한 번 태운다 | 행 판은 높이가 내용으로 정해져 지난번 높이로 자리를 잡는다 |
| ! | 행 판의 `BG`, `Frame` 에 `LayoutElement.ignoreLayout` 을 켜고 배경 `Image` 를 판 루트에 두지 않는다 | 레이아웃이 배경까지 줄로 세우고, 스프라이트 크기가 자동 높이를 이긴다 |
| ! | `_root` 는 `SafeArea` 인스턴스다. `Screen` 으로 물리지 않는다 | 위로 뒤집힌 툴팁이 노치 밑으로 들어간다 |
| = | 고정 판 둘은 굽지 않고 켜고 끈다. `PrefabAuto` 로 굽는 것은 행 판의 `TooltipRowComponent` 뿐이다 | 종류가 둘뿐이고 저작물이다 |
| = | 행은 `OnClose` 와 다음 `Open` 양쪽에서 반납한다 | 닫은 뒤 판에 남은 행 0 을 실측으로 확인했다 |
| · | 화면을 그림으로 남길 때는 Game 뷰에서 `ScreenCapture.CaptureScreenshot` 을 쓴다 | `UICamera` 가 Overlay 라 렌더 텍스처에는 UI 가 안 찍힌다 |

## 실패 신호

| 증상 | 원인 | 어디 |
|---|---|---|
| 툴팁이 지난번 크기로 자리를 잡는다 | 보정 전에 레이아웃 리빌드를 안 태웠다 | 자리 잡는 순서 |
| 위로 뒤집힌 툴팁이 노치 밑으로 들어간다 | `_root` 를 안전 영역이 아니라 화면으로 물렸다 | 자리 잡는 순서 |
| 행 판 높이가 내용을 안 따라간다 | `BG`, `Frame` 이 `ignoreLayout` 이 아니거나 배경이 판 루트에 있다 | 누른 자리에 뜨는 창 |
| 클릭이 아닌 경로로 연 툴팁이 엉뚱한 자리에 뜬다 | 창 안에서 포인터를 읽었다 | 누른 자리에 뜨는 창 |
| 렌더 텍스처에 UI 가 안 찍히고 지운 색만 나온다 | `UICamera` 가 `Main Camera` 스택의 Overlay 다 | 누른 자리에 뜨는 창 |

## 설계

### 누른 자리에 뜨는 창

툴팁은 누른 지점에서 열리고 화면 밖으로 안 나간다. 계통은 `Assets/Scripts/UI/Common/TooltipPopup.cs`
하나고 프리팹은 `UI/Popup/TooltipPopup`. 참조 구현은 dfw-client 의 `TooltipPopupBase.TrySetPosWithinScreen` 이다.

| | |
|---|---|
| 타입 | `WindowType.GlobalPopup` + `INonBlockingWindow`, 팝업(300) 위 600 에 뜨고, 「팝업 열림」으로 세지 않는다 |
| 등록 | `GameBaseManagement.AddWindows`, 모든 Management 가 상속하므로 어느 화면에서나 쓴다 |
| 부르는 법 | `ShowTooltip(screenPoint, 이름, 내용)`, `ShowTooltip(screenPoint, 아이콘, 이름, 내용)` |
| 닫는 법 | `Dim`(알파 0, `DimUI`) 을 누르면 닫힌다. 닫기 버튼이 없다 |

타입은 프리팹에 판으로 미리 들어 있고 켜고 끄는 것으로 고른다. 셋이다.

| 판 | 무엇 | 크기 | 행 |
|---|---|---|---|
| `NameDescPanel` | 이름 + 내용 | 560 x 200 고정 | |
| `IconNameDescPanel` | 아이콘 + 이름 + 내용 | 560 x 240 고정 | |
| `TitleRowsPanel` | 제목 + N행 | 560 x 내용만큼 | `TooltipRowComponent` 를 `PrefabAuto` 로 N개 |

앞의 둘은 `PrefabAuto` 로 굽지 않는다. 종류가 둘뿐이고 저작물이다(`ToastWindow` 가 같은 꼴: 글자 슬롯, 아이콘+글자 슬롯).
세 번째만 행을 굽는다. 행 수가 호출부마다 다르기 때문이다. 항목은 `TooltipRowEntry(Label, Value)` 로 넘긴다.

```csharp
_rateList.Clear();
BloodlineHelper.BuildRates(_rateList);
ShowTooltip(screenPoint, title, _rateList);
```

행 판만 `ContentSizeFitter` 를 쓴다. `VerticalLayoutGroup`(패딩 30/30/24/24, 간격 10) + `ContentSizeFitter(Vertical=PreferredSize)` 이고, `BG`/`Frame` 에는 `LayoutElement.ignoreLayout = true` 를 준다. 실측: 행 1 → 148, 행 3 → 260, 행 7 → 484.

자리 잡는 순서. 누른 지점 기준이고 네 줄이다.

1. `ScreenPointToLocalPointInRectangle(_root, screenPoint, uiCamera)` 로 지점을 `_root` 로컬로 옮긴다.
2. 기본은 누른 지점 위 (`+_pointGap`). 손가락이 아래를 가린다.
3. 위가 모자라면 아래로 뒤집는다.
4. 가로, 세로를 `_root.rect` 안으로 `Mathf.Clamp` 한다 (`_screenMargin`).

`_root` 는 `SafeArea` 인스턴스다. 화면(`Screen`)이 아니라 안전 영역으로 물려야 위로 뒤집힌 툴팁이 노치 밑으로 들어가지 않는다. 실측(1080×2280, safeArea 높이 2164): 탭 7자리 × 타입 2종 전부 안쪽 24 이상.

보정 전에 `LayoutRebuilder.ForceRebuildLayoutImmediate(panel)` 를 한 번 태운다. 고정 판 둘에는 무해하다.
글자는 고정 칸 안에서 autosize 로 줄인다([[CD 팝업 카드 규격]] 과 같은 규칙).

지점은 인자로 받는다. 참조 구현은 창 안에서 `Input.mousePosition` 을 읽지만, 부르는 쪽이 `eventData.position` 을 넘긴다.

쓰는 곳은 `BloodlineManagement`, `CombatManagement`(레벨업 카드 탭), `ElpisManagement` 가 `GameBaseManagement.ShowTooltip` 으로 부른다.
