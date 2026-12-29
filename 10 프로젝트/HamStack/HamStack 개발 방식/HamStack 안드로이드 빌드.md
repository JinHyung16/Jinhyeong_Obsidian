---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 안드로이드 빌드

상위: [[HamStack 개발 방식]]

| 항목 | 값 |
|---|---|
| 패키지 이름 | `com.jinhyeong.hamstack` |
| 최소 버전 | API 25 |
| 화면 | 세로 고정 |
| 걸린 시간 | 약 1분 30초 |
| apk 크기 | 67MB (2026-12-21) |

## 뽑기 전

1. 씬을 저장한다. 저장 안 한 씬이 있으면 대화 상자가 떠서 빌드가 멈춘다.
2. 그림을 바꿨으면 `HamStack/Build Atlases` 와 `HamStack/Build Art Books` 를 누른다.
3. 시트를 바꿨으면 받아 둔다. [[HamStack 데이터 표와 시트]]

빌드가 끝나지 않으면 [[HamStack 안드로이드 빌드가 멈춘 원인]] 을 본다.

## 용량을 줄인 방법

그림을 `Resources` 밖으로 옮겨 apk 를 105MB 에서 67MB 로 줄였다. `Resources` 안의 그림은 아틀라스와 원본이 둘 다 빌드에 들어간다. 지금은 그림이 `Assets/Art/Sprites` 에 있고, `Resources/ArtBooks` 의 목록 에셋이 가리킨다. 자세한 수치는 [[HamStack 런타임 생성과 그림 중복 걷어내기]].

## 출시 전에 할 것

- Play Console 의 앱 ID 를 `Window > Google Play Games > Setup` 에 넣는다. 안 넣으면 빌드는 되지만 로그인이 안 된다.
- 결제, 광고, 실기기 확인. [[HamStack 계정과 상품]]
