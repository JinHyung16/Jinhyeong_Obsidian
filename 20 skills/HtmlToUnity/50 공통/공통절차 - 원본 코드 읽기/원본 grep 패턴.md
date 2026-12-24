---
분류: 공통
성격: 방향
tags:
  - htmltounity
---

# 원본 grep 패턴

상위: [공통절차 - 원본 코드 읽기](공통절차%20-%20원본%20코드%20읽기.md)

## 요약

- 함수명과 CSS 클래스명은 원본마다 다르다.
- 모양만 쓰고 이름은 그 원본의 것으로 바꾼다.

## 설계

```bash
# 화면/함수 찾기
grep -n "function drawBay\|function drawSpaceWindow" 원본.html
# CSS 규칙
grep -n "^\.collect-chip\|^\.stat{" 원본.html
# 화면이 부르는 draw 트리를 재귀적으로 끝까지 편다
grep -n "function drawBay" -A 12 원본.html
# 그리기 파라미터를 전수로 뽑는다 (연출 필수)
grep -n "lineWidth\|shadowBlur\|globalAlpha\|globalCompositeOperation" 원본.html
# 메인 루프의 게이트 조건 (클라 필수)
grep -n "_loopBody\|requestAnimationFrame" -A 6 원본.html
```
