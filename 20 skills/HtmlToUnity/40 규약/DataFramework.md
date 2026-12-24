---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# DataFramework

시트에서 JSON 으로, JSON 에서 Container 로 간다.

## 문서

- [JSON 전용과 엑셀 승격](JSON%20전용과%20엑셀%20승격.md)
- [데이터 폴더와 파이프라인](데이터%20폴더와%20파이프라인.md)
- [시트로 옮길 값 고르기](시트로%20옮길%20값%20고르기.md)
- [DataManager 만들기](DataManager%20만들기.md)
- [GameRoot 로 데이터 접근](GameRoot%20로%20데이터%20접근.md)
- [DataFramework 함정](DataFramework%20함정.md)

## 노트 자리

- 방향 노트다. 기본값과 이유를 준다. 판단 대상이 아닌 것은 [원칙](HtmlToUnity%20원칙.md) 에만 있다.
- 상위는 [PD](PD.md) 다. 사용자는 [Transfer_Programmer](Transfer_Programmer.md) 다.
- HTML5 원본의 JS 상수·테이블을 게임이 읽는 데이터로 만드는 기본 설계다.
- 하위 노트는 [JSON 라이브러리](DataFramework%20-%20JSON%20라이브러리.md), [시트 컨벤션](DataFramework%20-%20시트%20컨벤션.md), [컨테이너](DataFramework%20-%20컨테이너.md) 셋이다. 원본의 표를 시트로 옮기는 순서는 [기획 데이터 시트 이전](DataFramework%20-%20기획%20데이터%20시트%20이전.md) 에 있다.

### 규칙

- #강제 [원칙 R7](HtmlToUnity%20원칙.md#R7) 컨테이너로 조회가 성공해야 이관이다. 파일만 있는 것은 이관이 아니다.

## JSON 라이브러리

- 전제는 JSON 역직렬화 수단 하나다. 라이브러리는 프로젝트가 고른다.
- 요구 능력 4가지가 수단을 고르는 조건이다.
- 주의: Unity 내장 `JsonUtility` 는 넷 다 안 되므로 못 쓴다.
- 요구 능력, 선택지, 접점 격리는 [DataFramework - JSON 라이브러리](DataFramework%20-%20JSON%20라이브러리.md) 에 있다.

## 시트 컨벤션

- 엑셀로 승격한 뒤의 규약이다.
- 시트는 3행 헤더다. 1행 컬럼명, 2행 타입, 3행부터 값이다.
- 기본 컨벤션이다. 프로젝트 컨벤션이 따로 있으면 그쪽이 이긴다.
- 컬럼 규칙, 배열, enum 시트는 [DataFramework - 시트 컨벤션](DataFramework%20-%20시트%20컨벤션.md) 에 있다.

## 컨테이너

- 컨테이너는 베이스, 자동 생성물, 사람이 쓰는 콘크리트 셋으로 나뉜다.
- `DataContainer` 가 로드 골격이고 Sub 훅이 그 외 컬럼 인덱스를 만든다.
- 검증 함수는 컨테이너에 같이 넣는다.
- 인터페이스, 코드, 검증은 [DataFramework - 컨테이너](DataFramework%20-%20컨테이너.md) 에 있다.
