---
층: 방법
tags: [계통/코드]
상태: 확정
갱신: 2026-09-07
---

# CD TMP 글자 래퍼 금지

상위: [[CD 코드 컨벤션]]

TMP 에 글자를 넣을 때 래퍼를 만들지 않는다.

`_text.SetText(str)` 로 쓰고 `SetText(_text, str)` 같은 래퍼를 만들지 않는다.

- `text.gameObject.SetActive(...)` 를 끼우지 않는다. 빈 문자열은 TMP 가 어차피 아무것도 안 그리고, `SetActive` 는 `OnEnable`/`OnDisable` 콜백과 캔버스 재빌드를 태워 문자열 대입보다 훨씬 비싸다.
- `null` 이 들어가도 안전하다. TMP 가 길이 0으로 처리한다. `?? string.Empty` 를 붙이지 않는다. 삼항(`cond ? a : null`)은 타입이 `string` 으로 정해져 문제없다.
- 클래스마다 `private static void SetText(...)` 를 다시 만들지 않는다. 여러 화면이 같은 처리를 해야 하면 `Scripts/Helper` 의 공용 정적 클래스에 한 번만 둔다.
