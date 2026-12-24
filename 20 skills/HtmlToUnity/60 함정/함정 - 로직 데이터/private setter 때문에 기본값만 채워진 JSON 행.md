---
분류: 함정
성격: 방향
tags:
  - htmltounity
  - 함정
---

# private setter 때문에 기본값만 채워진 JSON 행

상위: [함정 - 로직 데이터](함정%20-%20로직%20데이터.md)

옛 번호: #7, 파트: Design, Client
- 증상: 예외 없이 모든 행이 기본값이 된다.
- 원인: JSON 행 클래스의 setter 가 `private` 이라 역직렬화가 값을 넣지 못했다.
- 방향: 행 클래스 setter 는 `public` 으로 두고, 로드 뒤 행 수 어설션을 건다.
- 관련: [DataFramework](DataFramework.md)
