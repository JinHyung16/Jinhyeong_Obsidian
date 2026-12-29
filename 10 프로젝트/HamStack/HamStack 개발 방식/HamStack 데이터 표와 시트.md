---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 데이터 표와 시트

상위: [[HamStack 개발 방식]]

기획자가 바꿀 값은 Drive `GameData` 폴더의 시트가 원본이다. 시트 하나가 표 하나고, 게임은 받아 온 JSON 만 읽는다.

| 시트 | 줄 | 내용 | 받는 파일 (`Assets/Resources`) |
|---|---|---|---|
| `Config` | 28 | 행동력, 가격, 열리는 판, 보상, 레벨, 등급 식 | `GameData/Config.json` |
| `Product` | 7 | 상품 | `GameData/Product.json` |
| `Stage` | 1,000 | 판 데이터. 한 줄이 한 판 | `Data/Levels.json` |
| `Furniture` | 100 | 가구 이름, 자리, 값, 단계, 찾아오는 햄스터 | `GameData/HomeInfo.json` |
| `Room` | 20 | 방 이름과 색 | 같은 파일 |
| `Skin` | 34 | 햄스터 이름, 방, 모자, 색 | 같은 파일 |

## 고치는 순서

1. 메뉴 `HamStack/Sheet/1 Sign in`. 브라우저에서 동의는 사람이 누른다.
2. 시트에서 값을 고친다.
3. 메뉴 `HamStack/Sheet/3 Pull all tables`. 전부 받거나 하나도 안 쓴다.
4. Play 로 값이 바뀐 것을 본다. 판 데이터를 고쳤으면 [[HamStack 검증 방법]] 의 전 판 풀이를 돌린다.

- `2 Push all default tables` 는 시트가 없을 때만 올린다. `Config` 는 있는 줄을 두고 빠진 키만 끝에 붙인다. 기획자가 고친 값을 덮지 않는다.
- 로그인용 클라이언트 값은 EditorPrefs(`hamstack.google.id`, `hamstack.google.secret`)에만 둔다. 문서와 저장소에 적지 않는다.
- 코드는 `Assets/Scripts/Editor/GameDataSheets.cs`.

## 코드에서 읽기

- `GameConst` 는 상수가 아니라 `Config` 표를 읽는 속성이다. 기본값 목록이 같이 있어 파일이 없어도 돈다.
- 새 값을 더할 때는 `GameConst` 에 속성과 기본값을 넣고, 올리기로 시트에 키를 붙인다.
- 새 저장의 처음 골드와 행동력은 새로 만드는 자리 한 곳에서만 넣는다. 직렬화 클래스의 필드 초기값에 설정값을 쓰면 에러가 난다.

## 시트에 안 두는 것

한 판 안의 연출 시간과 화면 칸 크기는 연출이라 코드와 클립에 둔다. [[HamStack 연출 클립]]

## 확인한 것

- 올린 뒤 전부 받아 앞의 것과 비교해 판, 가구, 방, 햄스터, 상품이 모두 같았다(2026-12-20).
- 등급 식을 표로 옮긴 뒤 1~1000판의 등급이 옛 식과 모두 같았다.

## 규약과 다른 것

- 시트 헤더가 3행이 아니라 1행이다. [[HamStack 원본과 다르게 둔 것]]
- 데이터 컨테이너를 거치지 않고 `JsonUtility` 로 직접 읽는다. [[HamStack 프레임워크 이식 계획]]

일반 방법은 [[DataFramework - 기획 데이터 시트 이전]].
