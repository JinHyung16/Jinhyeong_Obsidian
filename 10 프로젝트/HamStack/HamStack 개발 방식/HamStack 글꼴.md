---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 글꼴

상위: [[HamStack 개발 방식]]

| 글자 | 글꼴 |
|---|---|
| 한글이 든 글자 | NotoSansKR Medium |
| 한글이 없는 숫자 글자 | LilitaOne |

- 파일은 `Assets/Resources/Fonts/` 에 있다. 첫 화면 로고 같은 큰 글자는 NotoSansKR Bold 를 쓴다.
- `UiKit` 이 글자 값을 보고 글꼴을 고른다(`IsNumeric`). 화면 코드에서 글꼴을 직접 정하지 않는다.
- 원본의 손글씨(감자꽃마을)는 한글이 2,350자뿐이라 버렸다. CuteDragon 과 같은 세트다.
- 공용 규칙은 [[폰트 쓰는 규칙]] 의 「기본 글꼴 세트」.

## 남은 것

- 손글씨 파일 `Hand.ttf` 가 아직 `Resources/Fonts` 에 있다. 가리키는 프리팹과 코드는 없지만 `Resources` 안이라 빌드에 들어간다.
- Noto 의 줄 높이가 손글씨보다 커서 빠듯한 칸은 잘릴 수 있다. 로비, 갈아입기, 지도는 눈으로 봤고 판과 팝업의 글자는 이 기준으로 따로 보지 않았다.
