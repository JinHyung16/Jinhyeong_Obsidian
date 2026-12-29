---
층: 방법
tags: [계통/아트, 계통/리소스]
상태: 확정
갱신: 2026-12-28
---

# CD 엘피스 자세 그림

상위: [[CD 일러 파이프라인]], 카테고리: 리소스

엘피스마다 로비, 정보 화면, 패키지, 크리스마스 그림 한 장씩이다. 무엇이 어디에 보이는지는 [[엘피스 화면 의상]] 이 정한다.

## 요약

1. 파일은 `Assets/_Art/Characters/Pose/<이름>/<이름 소문자>_lobby|detail|package|christmas.png`, 684x1000 이다. 네 장이 2048 아틀라스 한 장에 들어간다.
2. 아틀라스는 `Character<이름>Pose`, 어드레서블은 GameArt_Atlas 의 `art_atlas_character_<이름>_pose` 다. 로비와 상점이 기본 그림 아틀라스와 따로 올리고 내린다.
3. 경로는 ElpisData 의 `LobbyIllustrationPath`, `DetailIllustrationPath`, `PackageIllustrationPath`, `ChristmasIllustrationPath` 다. 화면은 `ElpisHelper` 의 `LobbyIllustrationOf`, `DetailIllustrationOf`, `PackageIllustrationOf` 만 부른다.

## 규칙

- 기본 일러를 참고 그림으로 넣은 편집 모델(Flux.2 klein)로 자세만 바꾼다. 얼굴, 뿔, 꼬리, 옷은 참고 그림을 따른다.
- 832x1216 흰 배경으로 뽑고 BiRefNet 으로 몸을 따고, 몸 밖 이펙트는 채도로 따서 합친다. 머리와 발 자리를 기본 일러와 맞춘다.
- 스칼렛 건틀릿은 오른팔 하나다. 새 자세를 뽑을 때 `scarlett_lobby.png` 를 참고 그림으로 넣는다.
- 스칼렛 전투 모습의 건틀릿은 `scarlett_gauntlet.png` 파츠다. 프리팹 `rig/body/gauntlet` 에 붙고, 왼팔의 금 팔찌를 검은 반장갑으로 덮는 그림도 이 한 장에 들어 있다.
- `Characters/<이름>` 폴더 안에 넣지 않는다. 그 폴더 전체가 기본 아틀라스에 묶여 두 번 실린다.

## 실패 신호

- 손이 셋이거나 건틀릿이 바닥에 하나 더 놓인다. 소품을 「바닥에 놓고」 로 적으면 난다. 팔에 끼운 모양으로 적는다.
- 배와 다리가 드러나게 옷이 바뀐다. 학생과 아이 체형은 옷이 덮는 자리를 문장으로 적는다.

관련: [[CD 아틀라스와 빌드]], [[CD 어드레서블]]
