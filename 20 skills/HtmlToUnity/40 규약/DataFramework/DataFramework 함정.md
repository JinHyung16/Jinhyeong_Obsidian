---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# DataFramework 함정

상위: [DataFramework](DataFramework.md)

## 요약

- JSON·클래스가 다 있어도 등록이 빠지면 안 읽는다. 에러도 없다.
- 자동 생성물을 직접 고치면 다음 생성에 날아간다.

## 설계

| 함정 | 증상 | 대응 |
|---|---|---|
| 콘크리트 컨테이너 미작성, `ContainerRegister` 등록 누락 | JSON·클래스가 다 있는데 안 읽는다. 에러도 없다 | 새 테이블은 `AllValues.Count` 를 찍어 확인 |
| Generated 직접 수정 | exporter 재실행에 날아간다 | 시트나 exporter 를 고친다 |
| 헤드리스 하네스에서 컨테이너 null | `GameRoot.Instance.XxxContainer` 가 null → 코드 폴백값으로 돈다 | `InitializeFromJson` 으로 직접 세운다 |
| `~Id` 라는 이름의 참조 컬럼 | int 로 오해해 잘못 조회한다 | `~Code` 로 바꾼다 |
| enum 이름 규칙 위반 | 파이프라인 경고 | 시트를 고친다. 생성 코드는 다음 생성에 덮인다 |
| 배열 표기 꼬리 오타 | 조용히 string 컬럼이 된다 | exporter 로그에서 타입 확인 |
| 계수를 코드에 하드코딩 | 밸런스가 시트 밖에 흩어진다 | `*ConfigData` 시트로 뺀다. 폴백값은 코드에 두고 원본 행은 프로젝트 문서에 적는다 |
