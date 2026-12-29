---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-06
---

# CD 색과 글자 자리

상위: [[CD 구조색과 글자]]

색, 글자.

| 어디에 | 무엇 | 관문 |
|---|---|---|
| 프리팹 | 프리팹의 `Image`/`TMP` 가 그대로 들고 화면에 나가는 색 | 인스펙터 |
| `ColorData` 표 | 코드가 상태로 고르는 색, 여러 화면이 공유하는 어휘 | `ColorHelper.Get(ColorType)`, TMP 는 `ColorHelper.Hex(ColorType)` |
| 스타일 표 | 한 화면 안에서 다른 값(굵기, 알파, 크기)과 짝지어 움직이는 계조 | `ClientScriptableObjectData/` 의 `~StyleData` 표, 컨테이너로 읽는다 ([[연출 수치 표\|연출 수치는 표가 든다]]) |

- 「색은 프리팹」은 프리팹이 그 색을 들고 나갈 때뿐이다. 런타임에 `Instantiate` 해서 코드가 곧바로 덮거나 메시를 직접 굽는 자리는 색을 들 `Image` 조차 없다. 거기 박힌 `[SerializeField] Color` 는 진실 소스가 아니라 값 보관함이다.
- 옮겼으면 코드 기본값을 지운다. 두 벌이면 코드는 안 따라오는데 어떤 검사에도 안 걸린다.
- hex 리터럴을 클래스마다 다시 적지 않는다. 같은 색을 각자 들면 `#5fe89a`/`#5FE89A` 처럼 대소문자만 다른 쌍이 생긴다.
- 여러 Graphic 의 색을 상태마다 바꾸는 것은 `UIColorList`(Color 값), `UIConfigColorList`(`ColorType` 값) 키 리스트로 묶는다([[CD UI 컴포넌트 설계 원칙]]).
