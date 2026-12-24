---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# CSS animation 과 hover 옮기기

상위: [UIUX - 카드 장식](UIUX%20-%20카드%20장식.md)

## 요약

- 캡처에 절대 안 찍히는 것이 둘 있다. `animation` 과 `:hover` 다.
- 화면을 열 때 원본 CSS 에서 먼저 훑는다.

## 설계

```bash
grep -no "animation:[^;]*;" 원본.html | sort -u -t: -k3
grep -no "[^{]*:hover{[^}]*}" 원본.html
```

| 원본 | 성질 | 이식 |
|---|---|---|
| `animation: anHdBlink 1.05s steps(1,end)` | 계단. 한 주기에 두 값 | `UIBlink` (듀티 0.6) |
| `transition: transform .25s` + `:hover{rotate(40deg)}` | 상태 전이 | `UIHoverRotate` |

- `steps()` 는 계단 그대로 옮기는 것이 기본이다. 이유: 사인파로 바꾸면 한 주기에 두 값이라는 성질이 사라진다. 듀티는 0.5 가 아니라 원본 60% 다.
- `:hover` 는 무엇이 도는지 본다. `.set-gear:hover{transform:rotate(40deg)}` 는 버튼 판 전체가 돈다.
- 같은 `:hover` 규칙의 `border-color`·`color` 까지 한 컴포넌트가 쥔다.
