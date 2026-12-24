---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# 이관 UI 3계층

상위: [UIFramework](UIFramework.md)

## 요약

- 계층은 Window / Panel / Component 셋이다.
- 기본으로 Window 최상위 자식을 `XxxPanel` 단위로 자르고, 낱개 위젯은 패널 안에 둔다.
- 이유: 원본 구획과 패널이 짝지어져 대조가 쉽고, 창 루트가 구획 목록으로 읽힌다.

## 규칙

- Window 스크립트는 패널을 `[SerializeField]` 로 물고 프로퍼티로 노출만 하는 것이 기본이다. 이유: 로직은 Management 가 들고 창은 표기만 한다.

## 설계

| 계층 | 베이스 | 무엇 |
|---|---|---|
| Window / Popup | `BaseWindow` | 화면 한 장. Window 는 전체를 덮고, Popup 은 80% 이하로 뜬다 |
| Panel | `BasePanel : BaseComponent` | Window 안의 구획. 원본 flex 컨테이너 하나 = 패널 하나 |
| Component | `BaseComponent` | 재사용 최소 단위 (아이템 칸·스탯 줄·게이지) |
