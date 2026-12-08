---
tags: [계통/UI]
---

# UI 트윈

## 요약

코드 연출 수단은 트윈 유틸 하나로 통일한다. 코루틴, 수동 보간, 거동별 MonoBehaviour 를 섞지 않는다.

끊는 자리를 안 잡으면 샌다. `Canvas.enabled = false` 로 숨기는 패널은 `OnDisable` 이 안 불린다.

## 규칙

| 등급 | 규칙 | 근거 |
|---|---|---|
| 필수 | 코드 연출은 트윈 유틸 하나다 | 끊는 자리가 계통마다 갈린다 |
| 필수 | UI 위 이펙트(불꽃, 반짝임, 빛 번짐)는 트윈이 아니라 `ParticleSystem` 으로 만든다. 트윈은 등장, 눌림 같은 UI 몸 움직임만 든다 | Overlay, Camera 캔버스의 UI 사이에 파티클을 끼워 그리려면 정렬 구성이나 UI 파티클 렌더러가 따로 필요하다. 수단이 있는지 먼저 확인한다 |
| 필수 | 끝나지 않는 루프는 핸들을 들고 `Kill()` 하거나 대상 수명에 묶는다 | 완료 처리 Kill 은 루프에 안 먹는다 |
| 필수 | `Canvas.enabled` 로 숨기는 패널은 숨기는 자리에서 직접 끊는다 | `OnDisable` 이 안 불려 계속 돈다 |
| 필수 | 연출 수치(초, 알파, 크기, 지연)는 연출 수치 데이터(ScriptableObject 등)에 둔다. `[SerializeField]` 와 코드 상수로 흩지 않는다 | 기획과 QA 가 같은 자리에서 본다. 이름과 타입 검사를 걸 수 있다 |
| 기본 | 기본은 unscaled time. 게임 시간에 묶을 것만 끈다 | 일시정지 중에도 도는 것이 UI 연출의 기본이다 |
| 기본 | CSS `cubic-bezier()` 는 같은 곡선의 이징 타입으로 대응시킨다. `SmoothStep` 으로 맞추지 않는다 | 같은 시간에 다른 궤적이 된다 |
| 기본 | 들어오는 쪽만 연출하고 나가는 쪽은 즉시 끈다. 시퀀스 길이만큼 버튼을 잠근다 | 둘 다 움직이면 화면이 두 번 흔들리고, 중간에 끊으면 순간이동한다 |
| 기본 | 여러 단계는 지연으로 겹쳐 깔고 핸들을 모아 한 번에 `Kill` 한다 | 완료 콜백 사슬은 중단이 안전하지 않다 |

## 트윈 유틸의 모양

`DontDestroyOnLoad` 관리자 하나가 매 프레임 한 곳에서 돌린다.

| 호출 | 대상 |
|---|---|
| `Tween.Play(duration, t => ...)` | 0~1 진행률(나머지의 바닥) |
| `Tween.Value(from, to, duration, v => ...)`, `Tween.Color(...)` | 임의의 수, 색 보간 |
| `Tween.Fade(graphicOrGroup, to, duration)`, `Tween.Tint(graphic, to, duration)` | 알파, 색 |
| `Tween.Move(rect, to, duration)`, `Tween.Scale(rect, to, duration)` | RectTransform |
| `Tween.Delay(seconds, done)` | 지연 실행 |
| `Tween.Loop(elapsed => ...)` | 지속. 스핀, 펄스, 점멸, 흐름은 이 위에 만든다 |

- 대상을 받는 호출(Fade, Tint, Move, Scale)은 대상 수명 링크를 자동으로 건다. 대상 없는 호출(Play, Value, Color)은 직접 건다.
- `Loop` 콜백은 진행률이 아니라 시작 후 누적 시간(초)을 받는다. 프레임 간격이 필요하면 직전 값을 들고 뺀다.
- 루프에는 끝점이 없으므로 `Kill(complete: true)` 는 무시된다.
- `SetEase`, `SetDelay`, `SetLink`, `SetOnComplete` 는 핸들을 되돌려 체이닝한다.

## 끊는 법

- 핸들을 필드로 들고 `Close()`(또는 `OnDestroy`)에서 `Kill()` + `null` 대입한다. 대상에 걸린 것을 전부 끊는 `Kill(link)` 도 둔다.
- `Canvas.enabled = false` 는 GameObject 가 살아 있어 트윈이 계속 돈다. 숨기는 자리에서 끊는다.
- 링크 대상이 파괴되면 관리자가 다음 프레임에 걷어낸다. 링크가 없으면 안 걷힌다.

## 연출 컴포넌트

연출은 소유한 Window/Panel/Component 가 건다. 대상은 그 스크립트의 `[SerializeField]`, 수치는 데이터가 들고, 표시 시점에 걸고 `Close()` 에서 끊는다.

- 프리팹에 붙이는 연출 컴포넌트는 범용 하나만 둔다. 창이나 오브젝트에 붙는 반복 연출(팝, 밀어 올리기, 손가락 탭 등)을 타입으로 고르고 `PlayOpen()`, `PlayClose()` 로 부른다. 연출 본문과 수치는 MonoBehaviour 가 아닌 `[Serializable]` 클립 클래스가 든다.
- 여러 대상이 짝지어 움직이는 연출은 범용 컴포넌트에 맡기지 않고 소유 스크립트가 건다.
- `Update` 로 도는 연출 전용 MonoBehaviour(스핀, 점멸, 펄스)를 새로 만들지 않는다.
- 접기 연출(높이 0↔내용)에서 자식을 `SetActive(false)` 로 끄지 않는다. 내용 높이를 못 재서 한 프레임에 튀고 형제도 튄다. 부모 레이아웃이 매 프레임 재분배하는 것이 연출의 본체다. 높이 측정은 `LayoutElement` 를 잠깐 끄고 `ForceRebuildLayoutImmediate` 후 읽는다.

## 모바일 2D 전환

- RectTransform 하나만 움직이는 연출을 먼저 고른다. 이동, 스케일은 트랜스폼 1개고, `CanvasGroup` 크로스페이드는 자식 그래픽 전부를 매 프레임 더럽힌다. 자식이 수백 개면 저사양에서 걸리고 수십 개면 괜찮다.
- 들어오는 쪽만 연출한다.
- 연타는 시퀀스 총 길이만큼 버튼을 잠가 막는다.
- 여러 단계 시퀀스는 지연으로 겹치고 핸들을 `List` 에 모아 한 번에 끊는다.

충격감(탕 하고 박히는 느낌)은 이징으로는 안 나온다. 목표에 `InQuad`(가속 → 하드 스톱)로 도착한 뒤, `recoil * sin(t·π)` 만큼 들어왔다 되돌아오는 짧은 트윈(0.1초)을 잇는다. `OutBack` 은 끝에서 넘어갔다 오는 것이라 반대다.

## RectMask2D 는 하위 Canvas 를 클리핑하지 못한다

화면 밖으로 미끄러지는 패널은 잘라 줄 뷰포트가 필요한데, 안쪽 패널이 `overrideSorting` 캔버스를 가지면 마스크가 안 먹는다.

- 안쪽 `Canvas` 를 떼고 뷰포트 캔버스 하나가 정렬을 갖는다(하이어라키 순서로 앞뒤).
- 또는 마스크를 포기하고 이동 거리를 줄인 뒤 알파로 마무리한다.

`Canvas` 를 떼면 `Canvas.enabled` 로 숨길 수 없다. `SetActive` 로 바꾸면 `OnDisable` 이 돌아, 거기서 풀 반납을 하면 전환마다 내용이 사라진다. `CanvasGroup`(`alpha` + `blocksRaycasts`)으로 숨긴다.

예외: 마스크와 `overrideSorting` 캔버스가 같은 GameObject 면 먹는다.

## 연출 캡처

에디터가 포커스를 잃은 상태에서 코드로 전환을 걸고 바로 캡처하면 첫 프레임부터 끝 상태가 나온다. 버그가 아니라, 멈췄던 다음 프레임의 `unscaledDeltaTime` 이 수 초로 잡혀 트윈이 한 번에 끝난 것이다.

1. 에디터 창을 앞으로 가져온다.
2. `Application.onBeforeRender` 훅의 프레임 카운터로 몇십 프레임 뒤 훅 안에서 전환을 부른다.
3. `realtimeSinceStartup` 기준으로 캡처한다. 필요하면 연출 시간을 잠깐 10배로 늘리고 되돌린다.
4. 훅은 마지막에 스스로 뗀다. 정적 훅은 남으면 다음 실행에 영향을 준다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 패널을 숨겼는데 트윈이 돈다 | `Canvas.enabled = false` 는 `OnDisable` 을 안 부른다 |
| 완료 처리 Kill 이 무시된다 | 루프에는 끝점이 없다 |
| 패널이 마스크에 안 잘린다 | 안쪽 `overrideSorting` 캔버스 |
| 전환마다 패널 내용이 사라진다 | `SetActive` 의 `OnDisable` 이 풀 반납을 한다 |
| 캡처가 첫 프레임부터 끝 상태다 | 포커스 잃은 뒤의 큰 `unscaledDeltaTime` |

수명 짝은 [[UI 프레임워크]].

구현 예: [[CD UI 트윈]]
