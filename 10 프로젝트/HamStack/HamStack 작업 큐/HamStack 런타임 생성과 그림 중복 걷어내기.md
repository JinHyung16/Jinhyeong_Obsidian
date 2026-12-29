---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 런타임 생성과 그림 중복 걷어내기

상위: [[HamStack 작업 큐]]

2026-12-20 ~ 21.

| 항목 | 상태 |
|---|---|
| 주석 | 완료. `Assets/Scripts`(에디터 코드는 `Assets/Scripts/Editor`) 66개 파일의 `//`, `///` 전부 제거(문자열 안은 보존). 컴파일 0 오류, 규칙 코어 테스트 PASS, 실행 확인 |
| 아틀라스 | 햄스터(기본+스킨 34)·가구·모자·풍경에 이어 `Common`(원·둥근 네모·고리·모양 아이콘) 추가. `Art/UI` 는 **못 묶음**: 코드가 같은 그림에 다른 피벗으로 `Sprite.Create` 해서 쓰므로 아틀라스에 못 들어감 |
| 생성기 위치 | `Gen*`·`MakeSprite`·모양 만들기를 런타임 `ArtLibrary`/`ShapeFactory` 에서 `Assets/Scripts/Editor/CommonArtFactory`·`CommonArtShapes` 로 옮김(빌드에 안 들어감) |
| 런타임 생성 | 완료(2026-12-20). 판 화면 코드(`PlayWindow`·`.Tips`·`FxLayer`·`DotPool`·`HamView`)에 `new GameObject`/`AddComponent`/`UiKit.Node·Img·Label·Panel` 0. `PlayWindow.prefab` 의 `Board` 에 그루터기·버섯(10)·햄스터 `HamView`(5)·유령 칸(5)·잎·언덕·해바라기·금·취소·말풍선·잔치·팁 말풍선을 미리 배치하고 활성/위치만 토글(최대 수는 `PlayWindow.MaxHams`/`MaxTiles`, 1000판 데이터 최대 5/10). 길·줄기·화살점은 `PlayDot`, 이펙트(먼지·하트·음표·별·잎·색종이·부스러기)는 `PlayWindow.prefab` `Fx` 아래 `ParticleSystem` 9개(종류별 재질 `PlayFx*.mat`, 중력·페이드·크기 곡선은 모듈)를 `Emit` 으로 쏘고, 떠오르는 글자는 `PlayFxSay` 프리팹 + `ObjectPool`. `WindowKit` 은 `Editor` 로 이동. 1~13판 해결·짐·되살리기·팁·조준 확인, 컴파일·규칙 테스트 PASS. 햄스터 뛰기·잔치 등 판 연출은 [[HamStack 판 연출 클립 이관]] 참고. 다른 창(`Lobby`·`StageMap` 등)의 런타임 조립은 이 점검 밖 |
| 최적화 넷 | 미측정: 프로파일러로 프레임당 할당, 풀링, 중앙 틱(창 틱은 이미 중앙) |
| Resources 중복 | **해결(2026-12-21)**: 그림을 `Assets/Resources/Art` → `Assets/Art/Sprites` 로 옮기고, 폴더마다 그림 목록 에셋(`Resources/ArtBooks/*.asset` 40개, 메뉴 `HamStack/Build Art Books`)이 스프라이트를 직접 참조하도록 `ArtLibrary` 를 바꿈. 안드로이드 빌드 리포트: 원본 텍스처 3947개(378MB) → 18개(2.7MB), apk 105MB → 67MB. 남은 18개는 머티리얼이 직접 쓰는 파티클 텍스처. 홈 정보 JSON 은 `Resources/GameData/HomeInfo.json`. 새 그림을 넣으면 `Build Art Books` 를 다시 돌려야 함 |

- 첫 화면·로딩 연출은 코드 계산을 걷어내고 애니메이션 클립으로 옮김(`Assets/Animations/UI`: Title.controller(Intro→Idle), Loading_Fade.controller(In→Hold→Out), Loading_Run.controller). 클립은 메뉴 `HamStack/Author Title Loading Anim` 이 굽는다. 로딩의 시간·속도·문구는 `Assets/Scriptables/UI/LoadingStyle.asset`. 창 코드는 상태를 읽고 부를 뿐. 그때는 다른 세션이 에디터를 쓰고 있어 눈으로 못 봤다. 지금 상태는 [[HamStack 영역별 상태]].

## 코드로 조립하던 UI 도우미 정리

- 안 쓰던 런타임 도우미 제거: `UiKit.Node/Img/Standing/Label/Panel/RoundImage/Dim`, `ArtLibrary.Round/Pixel`, 로비의 `Rect/Line/Pill/Chevron`. 실행 코드에서 GameObject 를 만드는 곳은 이제 풀의 `Instantiate(prefab)` 뿐.
- 프리팹 저작 도구가 쓰던 같은 도우미는 `Assets/Scripts/Editor/UiBuild.cs` 로 옮김(에디터 전용, 빌드에 안 들어감).
