---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 아틀라스와 그림 굽기

상위: [[HamStack 개발 방식]]

공용 규칙은 [[아틀라스와 빌드]] 를 따른다.

## 그림을 더하는 순서

1. PNG 를 `Assets/Art/Sprites` 의 맞는 폴더에 넣는다. `Hamsters/Base`, `Hamsters/SkinNN`, `Home/Furn`, `Home/View`, `Home/Hat`, `Common`, `UI` 다.
2. 기준점과 배율은 `ArtImportRules.cs` 가 파일 이름으로 정한다. 새 이름 규칙이 필요하면 그 파일에 먼저 더한다.
3. 메뉴 `HamStack/Build Atlases`, 이어서 `HamStack/Build Art Books` 를 누른다.
4. 그 그림이 나오는 화면을 연다.

## 정한 것과 잰 것

- 햄스터·가구·풍경·모자 PNG 는 스프라이트 한 장으로 임포트(기준점·배율은 `Assets/Scripts/Editor/ArtImportRules.cs` 가 파일 이름으로 정함), 원본은 무압축, 압축은 아틀라스가 함.
- 아틀라스 39개(`Assets/Art/Atlas`, 메뉴 `HamStack/Build Atlases`): 기본 햄스터(판에서 같이 뜸), 스킨별 34, 가구, 풍경, 모자, 공용 모양(`Common`). 패딩 4, 회전·타이트·밉맵 끔, Android·iOS ASTC 6x6.
- 확인: 스킨 햄스터 `sactx-…ASTC 6x6-Hamsters_Skin07` 2048², 기본 햄스터도 아틀라스 텍스처(ppu 400, 발끝 기준점 맞음). 집·판 화면 렌더 정상.
- 최적화(잰 값): 가구 칸 여백을 잘라 가구 아틀라스 37페이지 66MB → 4페이지 7MB, 전체 131MB → 74MB(ASTC 6x6, 스킨 34장은 쓸 때만 올라옴). 집 화면은 매 프레임 모델 훑기·문자열 이어붙이기·그림 재선택을 없앰(방을 다시 만들 때만 셈).
- 아직 안 한 것: 드로우콜 측정. 빌드 크기는 [[HamStack 안드로이드 빌드]] 에 있다.
- UI 폴더(원본 12장과 새 장치의 tunnel·exit·cushion 3장, 모두 15장)는 장면마다 기준점이 달라 코드에서 스프라이트를 만들어 쓴다(아틀라스 밖). 의도된 차이.
- 그림 굽기는 `HamStack_Verify/Bake/bake_all.js` 하나로 합쳤다(예전 3개 삭제, 이 스크립트도 2026-12-28 지움). 하위 폴더(Base/SkinNN/Furn/View/Hat)로 굽고 가구는 자르기+기준점 사이드카까지 한다. 임시 폴더에 구워 현재 프로젝트 파일 3,922장과 픽셀 비교: 차이 0, 기준점 일치.
- 컴피 UI: 사용자가 써도 좋다고 허용. 지금 그림은 원본 코드를 굽는 방식이라 쓰지 않았다.
