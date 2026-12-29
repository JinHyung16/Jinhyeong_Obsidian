---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 판 연출 클립 이관

상위: [[HamStack 작업 큐]]

2026-12-20 ~ 21. 지금 쓰는 방식은 [[HamStack 연출 클립]] 에 있고, 여기는 옮긴 기록이다.

- 사용자 지시로 볼트의 "풀링 개체에 Animator 금지" 규칙보다 우선해 풀링 햄스터 칸·떠오르는 글자에 Animator 를 붙임(규칙 충돌은 여기에만 기록).
- 방식: Animator 가 `HamView`·`StageView`·`PoseView` 의 public float 필드를 구동하고, 코드는 필드를 읽어 `UiKit.Place`/스케일/스프라이트에 대입만 한다. 효과마다 레이어 하나(전 레이어 Write Defaults 끔, 각 레이어에 값을 0으로 되돌리는 `Rest` 상태). 햄스터 13레이어(Intro·Move·Land·Sway·Shake·Cry·Full·Strain·Happy·Hold·Dance·Breath·Blink), 판 `Board` 7레이어(Quake·Nod·Win·Pulse·Bob·Zzz·Wobble). 클립·컨트롤러는 `Assets/Animations/Play`(`Play_Ham·Stage·Cancel·Bubble·Say.controller`), 메뉴 `HamStack/Author Play Anim`(제자리 수정·멱등, `Author UI Prefabs` 끝에서도 호출)이 샘플링해 굽는다. 연출 수치는 이 저작 파일에만 있다.
- 뛰기: 한 칸 뛰기(0.17초) 루프 클립이 진행값 `E`·호 높이(`ArcLow/High/Stack`)·공중 눌림을 내놓고, 코드는 선두 햄스터의 `normalizedTime`(칸 번호·끝 판정)과 `E` 로 출발점→도착점을 잇는다. 착지 눌림(스택 순번별 지연 포함)·흔들림·울기·들썩임·배부름·용쓰기(물방울 이벤트)·기쁨·조준 누름·이김 춤·숨쉬기·눈 깜빡임·첫 낙하(착지 이벤트로 소리·먼지)·잠 Zzz 가 클립.
- 잔치: `Win` 클립(5.2초) 하나가 꽃 맥동·딤 알파·씨앗 날기·씹기·표정/살집 단계·씨앗 줄어듦과 이벤트(닿았다·씹는 소리 4번·별 3개·가득·레벨·결과 카드 열기·색종이 켜고 끔)를 가진다. 색종이는 `ParticleSystem` 방출(초당 180)을 이벤트로 켜고 끈다. 취소 버튼 팝·말풍선 팝+출렁임(`PoseView`)·떠오르는 글자(`SayItem`, 프리팹 `PlayFxSay`: 래퍼+자식 Text)·팁 펄스(`Pulse` 루프)·꽃 흔들림·도토리 출렁임·화면 흔들림(Quake 3종)·고개 끄덕임도 클립.
- 확인(2026-12-20): 컴파일 오류 0(dotnet), 규칙 테스트 PASS(1000판 일치), ptr 하니스로 1~13판 해결·짐(스택 이동)·져서 이유 말풍선·되감기로 되살리기·업어 주기(8판)·이김 카드(잔치 전 과정)·조준 취소 버튼·잠자기 Zzz·흔들림 확인. Unity 콘솔은 프로젝트 오류 0(남는 InputSystem `HsMouse` 하니스 가상 장치 오류만 있음).
- 칸 이관(2026-12-21): `TileView`(칸 이미지 노드 10개 + 추락 이미지 1개에 Animator, 컨트롤러 `Play_Tile`·`Play_Fall`)가 `Grow`·`Sink`·`ShroomSx/Sy`·`FallOn/A/Y/K/Rot` 를 구동하고 `RefreshTiles` 는 읽어 대입만 한다. 판 시작 그루터기 등장(칸 번호×0.04초 지연 BackOut, `Grow0..9` 클립), 밟힘·착지 가라앉음+버섯 눌림·출렁임(`Bump` 0.3초), 금 간 칸 추락(`Fall` 0.45초, 끝나면 `FallOn`=0 으로 숨김)이 클립. `_bump`·`_time`·`_fallT` 삭제.
- 같이 옮김: 진 판 물방울 주기(`Drip` 레이어, 햄스터 순번별 4초 클립에 0.5초 간격·0.17초 어긋남 이벤트 `BeatDrip`, 되살리기에서 `StopDrip`), 콧노래 간격(`StageView` `Hum` 레이어: 처음 3초 `First`, 바쁠 때 매 프레임 `Hold` 2.5초로 되감기, 끝 이벤트 `CodeHum` 에서 `Gap0..8`=2.0~4.0초(0.25 단위) 중 무작위 선택), 튜토리얼 딤 페이드(`Play_TipDim`: `Play` 0.35·`Learn` 0.55 로 0.2초 올라감).
- 코드에 남은 시간 계산(이유): `PlayWindow._overT`(진 판의 이유 목록 순서·결과창 시각 `_resultLose`): 이유 개수가 판마다 달라 고정 클립이 안 되는 상태 기계. `Tips` 의 `A`·`_tipGap`·`Wait`(튜토리얼 진행 로직 타이머). `Advance` 의 `Pow(0.001, dt/0.2)`(출발점이 바뀌는 지수 따라가기 위치 보정). `Hum` 의 `Random`(콧노래 간격 선택·대상, 시간 계산 아님). 파티클 값의 `Random`.
- 차이(칸): 콧노래 간격이 연속 난수(2~4초)에서 0.25초 단위 9단계로 바뀜. 에디터 메뉴로 클립을 다시 구우면 Play 중이던 상태가 아닌 새 Play 에서만 컨트롤러가 정상으로 로드됨(재임포트 후 재진입). `PlayAnimAuthor` 는 클립 곡선을 `SaveAssetIfDirty` 로 즉시 저장해야 비지 않음(이전엔 재실행 시 빈 클립이 남을 수 있었음). 확인: 1~13판 해결, 버섯(41판)·금 간 칸(98판) 추락 값, 진 판 물방울(8판)·되살리기 후 정지, 판 시작 등장 스크린샷. 못 확인: 콧노래가 실제로 들리는 소리·음표, 칸 추락이 햄스터에 가려져 육안으로는 값(알파·y·크기·회전)만 확인.
- 차이: 말풍선·취소 버튼이 잠깐 가려졌다 다시 보이면 팝이 처음부터 다시 돈다(활성 토글이 Animator 를 초기화). 색종이는 방출 곡선이 파티클 모듈이라 무늬 크기가 가로세로 독립 난수. 이벤트는 프레임 경계에서 1프레임 이내로 늦을 수 있다. Animator 는 `dt` 상한(0.05)을 안 받는다.
