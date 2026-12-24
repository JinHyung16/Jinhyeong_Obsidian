---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# CSS 클래스 한 벌 옮기기

상위: [UIUX - 카드 장식](UIUX%20-%20카드%20장식.md)

## 요약

- CSS 클래스 하나가 만드는 요소를 낱개로 옮기면 반드시 하나가 빠진다.
- 한 클래스가 본체 + `::before` + `::after` 를 같이 그린다.
- 하나가 빠지면 그 클래스를 쓰는 모든 화면에서 빠진다.

## 설계

```css
.hud-frame{ border:1px solid var(--line); ... }                       /* 1) 외곽선 */
.hud-frame::before,::after{ width:32px;height:32px;
                            border:4px solid var(--cyan); opacity:.8; } /* 2) 좌상·우하 ㄱ자 */
```

- 사례: 코너만 옮겨 1px 외곽선이 팝업 아홉 곳에서 빠졌다.
- 기본은 클래스 하나 = 헬퍼 하나다. `AddHudFrame()` 처럼 한 벌을 붙이는 함수를 두고, `AddCornerTicks` 같은 조각 함수는 `private` 로 두어 밖에서 그것만 부르지 못하게 한다.
- 옮기기 전에 그 클래스 규칙 수를 세고 옮긴 수와 맞춘다. 클래스명은 원본마다 다르다.

```bash
# 클래스 본체 + 의사요소 + 다른 규칙의 오버라이드까지 한 번에
grep -no "\.hud-frame[^}]*}" 원본.html
grep -no "[^{}]*hud-frame::before[^}]*}" 원본.html   # 카드별 크기 오버라이드가 있다
```
