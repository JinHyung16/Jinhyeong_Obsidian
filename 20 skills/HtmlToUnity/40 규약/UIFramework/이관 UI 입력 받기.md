---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# 이관 UI 입력 받기

상위: [UIFramework](UIFramework.md)

## 요약

- `Button` 만으로는 HTML5 게임의 절반을 못 옮긴다.
- 기본으로 원본이 쓰는 입력을 전수로 세고 대응을 정한다.
- 이유: 센 입력이 대응표의 분모가 되고, 안 센 입력은 빠진 줄 모른다.

## 규칙

- #강제 [원칙 R1](HtmlToUnity%20원칙.md#R1) 원본의 실행 순서, 판정 좌표계, 입력 잠금과 해제 시점은 원본대로다.
- 원본의 실행 순서를 그대로 옮긴다. 이유: 원본이 `drop` 에서 먼저 바꾸고 `dragend` 에서 되돌리면 우리도 그 순서다. 「검사 후 실행」으로 뒤집으면 경계 케이스가 달라진다.
- 판정은 원본의 좌표계로 한다. 이유: 원본이 인덱스 차이(`±1`, `±width`)로 인접을 판정하면 우리도 인덱스로 한다. 화면 거리로 바꾸면 행 넘김 등 경계 거동이 사라진다.
- 입력 잠금도 옮긴다. 이유: 원본이 종료 시 `draggable=false` 를 걸면 해제 시점까지 옮긴다. 해제를 빠뜨리면 재시작해도 안 눌린다.

## 설계

| 원본 | Unity | 비고 |
|---|---|---|
| `click`, `onclick` | `Button` | |
| HTML5 DnD (`dragstart`·`dragover`·`dragenter`·`dragleave`·`drop`·`dragend`) | `IBeginDragHandler`, `IDragHandler`, `IEndDragHandler`, `IDropHandler` | 6종이 1:1로 안 맞는다. 어느 이벤트가 어느 핸들러가 되는지 표로 적는다 |
| `mousedown`, `mousemove`, `mouseup` | `IPointerDownHandler`, `IPointerMoveHandler`, `IPointerUpHandler` | |
| `touchstart`, `touchmove`, `touchend` | 위와 같음 (통합된다) | |
| `keydown` | Input System | |
| `:hover` | 터치에는 없다 | 모바일 타깃이면 전수로 세고 각각 판정한다 (버림 / 누름으로 대체 / 드래그로 대체). 빈칸은 판정 안 한 칸이다 |

```bash
# 원본 입력 전수 — 위 표의 분모
grep -nE "addEventListener|onclick=|draggable" 원본.js 원본.html
grep -nE ":hover|:active|cursor:" 원본.css
```
