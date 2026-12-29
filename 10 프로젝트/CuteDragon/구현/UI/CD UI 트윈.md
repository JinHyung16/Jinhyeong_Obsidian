---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-05
---

# UI 트윈

상위: [[CD UI 프레임워크]], 카테고리: UI

## 요약

`Game.Utility.Tween` 이 유일한 코드 연출 수단이다. 코루틴, 외부 트윈, 거동별 MonoBehaviour 를 쓰지 않는다. 프리팹에 붙는 연출 컴포넌트는 `UIMotion` 하나뿐이다.

끊는 자리를 안 잡으면 샌다. `Canvas.enabled = false` 로 숨기는 패널은 `OnDisable` 이 안 불린다.

## 규칙

| 등급 | 규칙 | 근거 |
|---|---|---|
| ! | 코드 연출은 `Game.Utility.Tween` 하나다. 코루틴, 수동 보간, 거동별 MonoBehaviour, 외부 트윈을 만들지 않는다 | 끊는 자리가 계통마다 갈린다 |
| ! | UI 위 이펙트(불꽃, 반짝임, 빛 번짐)는 트윈으로 만들지 않고 `ParticleSystem` 으로 만든다(캔버스 안에 그리던 `UIParticle` 은 코드에서 걷혀 그리는 수단이 지금 없다). 트윈은 등장, 눌림 같은 UI 몸 움직임만 든다 | 사용자 지시, [[UI 이펙트 그리기]] |
| ! | `Loop` 계열은 끝나지 않는다. 핸들을 들고 `Kill()` 하거나 `SetLink` 로 대상 수명에 묶는다 | `Kill(complete: true)` 는 `Continuous` 에 안 먹는다 |
| ! | `Canvas.enabled` 로 숨기는 패널은 숨기는 자리에서 직접 끊는다 | `OnDisable` 이 안 불려 트윈이 계속 돈다 |
| ! | 연출 수치(초, 알파, 크기, 지연)는 `ClientScriptableObjectData/` 의 `~StyleData` 표에 둔다. `[SerializeField]` 와 코드 상수로 두지 않는다 | 기획과 QA 가 유니티 없이 같은 자리에서 보고, 내보내기 게이트가 이름과 타입을 검사한다 |
| = | 기본이 `UnscaledTime` 이다. 게임 시간에 묶을 것만 `UnscaledTime = false` 를 준다 | 일시정지 중에도 도는 것이 UI 연출의 기본이다 |
| = | CSS `cubic-bezier()` 는 `EaseType` 대응(`Ease`, `EaseIn`, `EaseOut`, `EaseInOut`, `Standard`)을 쓴다. `SmoothStep` 으로 맞추지 않는다 | 같은 시간에 다른 궤적이 된다 |
| = | 들어오는 쪽만 연출하고 나가는 쪽은 즉시 끈다. 시퀀스 길이만큼 버튼을 잠근다 | 둘 다 움직이면 화면이 두 번 흔들리고, 중간에 끊으면 순간이동한다 |
| = | 여러 단계는 `SetDelay` 로 겹쳐 깔고 핸들을 모아 한 번에 `Kill` 한다 | 완료 콜백 사슬은 중단이 안전하지 않다 |

## 실패 신호

| 증상 | 원인 | 어디 |
|---|---|---|
| 패널을 숨겼는데 트윈이 계속 돈다 | `Canvas.enabled = false` 는 `OnDisable` 을 안 부른다 | 끊는 법 |
| `Kill(complete: true)` 가 조용히 무시된다 | `Continuous` 에는 끝점이 없다 | 지속(`Loop`) |
| 마스크가 안 먹어 패널이 안 잘린다 | 안쪽 패널이 `overrideSorting` 캔버스를 갖고 있다 | `RectMask2D` 는 하위 `Canvas` 를 클리핑하지 못한다 |
| 전환할 때마다 패널 내용이 사라진다 | `SetActive` 로 바꿔 `OnDisable` 이 풀링 개체를 반납한다 | `RectMask2D` 는 하위 `Canvas` 를 클리핑하지 못한다 |
| `execute_code` 로 탭 전환을 걸고 바로 캡처하면 첫 프레임부터 끝 상태다 | 버그가 아니다. 에디터가 포커스를 잃은 동안 멈췄다가 다음 프레임 `unscaledDeltaTime` 이 수 초로 잡혀 `TweenManager` 가 한 번에 끝냈다. PowerShell 로 유니티 창을 앞으로 가져온 뒤, `Application.onBeforeRender` 훅의 프레임 카운터로 몇십 프레임 뒤 훅 안에서 전환을 부르고 `realtimeSinceStartup` 기준으로 캡처한다. 필요하면 스타일 SO 시간을 잠깐 10배로 늘리고 되돌린다. 훅은 마지막에 스스로 뗀다 [[CD execute_code 로 건 정적 훅은 Play 를 다시 켜도 남아 남의 판을 바꾼다]] | 캡처 |

## 설계

### 애니메이션

`Game.Utility.Tween` 이 유일한 코드 연출 수단이다. `TweenManager`(`DontDestroyOnLoad` 싱글턴)가 매 프레임 한 곳에서 돌린다.

#### 시작하는 법

일회성

| 호출 | 대상 |
|---|---|
| `Tween.Play(duration, t => ...)` | 0~1 진행률을 직접 받는다 (나머지 전부의 바닥) |
| `Tween.Value(from, to, duration, v => ...)`, `Tween.Color(...)` | 임의의 수, 색 보간 |
| `Tween.Fade(Graphic\|CanvasGroup, to, duration)`, `Tween.Tint(graphic, to, duration)` | 알파, 색 |
| `Tween.Move(rect, to, duration)`, `Tween.Scale(rect, to, duration)` | RectTransform |
| `Tween.Delay(seconds, done)` | 지연 실행 |

`Fade`/`Tint`/`Move`/`Scale` 은 `SetLink(대상)` 이 이미 걸려 있다. `Play`/`Value`/`Color` 는 없다.

#### 시작하는 법

지속(`Loop`)

`Tween.Spin`, `Pulse`, `Blink`, `Drift` 는 전부 `Tween.Loop` 위에 있다.

- `Loop` 은 `Continuous` 라 콜백이 0~1 진행률이 아니라 「시작 후 누적 시간(초)」을 받는다. `deltaTime` 이 아니므로 프레임 간격이 필요하면 직전 값을 들고 빼서 쓴다. Duration 이 없고 끝나지 않는다. 반드시 핸들을 들고 `Kill()` 하거나 `SetLink` 로 대상 수명에 묶는다.
- `Kill(complete: true)` 는 `Continuous` 에 안 먹는다(끝점이 없으므로 조용히 무시된다).

#### 다듬는 법

`SetEase(EaseType)`, `SetDelay(초)`, `SetLink(Object)`, `SetOnComplete(Action)`, 전부 핸들을 되돌려 체이닝된다. 기본 `UnscaledTime = true` 라 일시정지 중에도 돈다.

#### 끊는 법

여기서 새는 사고가 난다

- 핸들을 필드로 들고 `Close()`(또는 `OnDestroy`)에서 `Kill()` + `null` 대입한다. `Tween.Kill(link)` 로 대상에 걸린 것을 전부 끊을 수도 있다.
- `Canvas.enabled = false` 로 숨기는 패널은 `OnDisable` 이 안 불린다. GameObject 가 살아 있으므로 트윈도 계속 돈다. 숨기는 자리에서 직접 끊어야 한다.
- `SetLink` 대상이 파괴되면 `TweenManager` 가 다음 프레임에 알아서 걷어낸다. 링크가 없으면 안 걷힌다.

#### 연출 수치는 어디에 두나

`ClientScriptableObjectData/` 의 `~StyleData` 표에 둔다. 그 화면이 이미 읽는 스타일 표가 있으면 거기에 컬럼을 더한다(증강 카드 반짝임은 `AugmentCardStyleData`). 없으면 공용 한 줄 표 `UITweenStyleData` 에 컴포넌트 이름을 앞에 붙인 컬럼으로 넣는다. 코드는 컨테이너로 읽는다. 프리팹에 남은 옛 직렬화 값도 지운다. `[SerializeField]` 는 연출이 움직일 대상(`Image`, `RectTransform`)을 잡는 데만 쓴다. [[연출 수치 표|연출 수치는 표가 든다]]

#### 프리팹에 붙이는 연출 컴포넌트는 `UIMotion` 하나뿐이다

연출은 소유한 Window/Panel/Component 가 건다. 대상은 그 스크립트의 `[SerializeField]` 고 수치는 스타일 표가 들며, 표시 시점에 걸고 숨김 시점(`Close()`)에서 `Kill` 한다.

- `UIMotion`(`BaseComponent`)은 창 전체나 한 오브젝트에 붙는 반복 연출 하나를 `UIMotionType`(`Pop`, `SlideUp`, `SlideSide`, `FingerTap`)으로 고르고 `PlayOpen()`, `PlayClose()` 로 부른다. 연출 본문과 수치는 `UIMotionClip` 을 상속한 평범한 `[Serializable]` 클래스(`PopMotionClip` 등)가 들고, 클립은 MonoBehaviour 가 아니다. 왜 이 모양인지는 [[UI 모션 클립]].
- 창 안에서 여러 대상이 짝지어 움직이는 연출(박스 페이드 등)은 `UIMotion` 에 안 맡기고 소유 스크립트가 건다.
- 그 밖의 연출 전용 MonoBehaviour 를 새로 만들지 않는다. `UISpin`, `UIBlink`, `UIDrift` 는 `Tween.Spin`, `Blink`, `Drift` 로 갔다. `UIPulse`(`Update` 로 도는 옛 컴포넌트)가 `WavePanel`, `RevivePopup` 프리팹에 남아 있으니 새로 쓰지 않고 `Tween.Pulse` 로 옮긴다.
- 접기 연출(높이 0↔내용)에서 자식을 `SetActive(false)` 로 끄지 않는다. 내용 높이를 못 재서 한 프레임에 튀고 형제도 같이 튄다. 자라는 높이를 부모 레이아웃이 매 프레임 재분배하는 것이 연출의 본체다. 높이 측정은 `LayoutElement` 를 잠깐 끄고 `ForceRebuildLayoutImmediate` 후 읽는다.

#### 모바일 2D 에서 과하지 않은 전환

- RectTransform 하나만 움직이는 연출을 먼저 고른다. 이동, 스케일은 트랜스폼 1개고, 크로스페이드는 `CanvasGroup` 이 자식 그래픽 전부의 알파를 매 프레임 더럽힌다. 자식이 수백 개인 패널에서는 저사양 기기에서 걸린다. 자식이 수십 개면 `CanvasGroup` 도 괜찮다.
- 들어오는 쪽만 연출한다. 나가는 쪽은 즉시 끈다.
- 연타는 버튼을 잠가 막는다. 시퀀스 총 길이만큼 `SetInteractable(false)` 하고 끝에 되돌린다. 중간에 끊고 새로 시작하면 어중간한 위치에서 순간이동한다.
- 여러 단계짜리 시퀀스는 `SetDelay` 로 겹쳐 깐다. 핸들을 `List<TweenHandle>` 에 모아 두고 한 번에 `Kill` 할 수 있어야 중단이 안전하다.

「탕」(끝판 충격)은 반동 트윈 하나로 낸다. 이징으로는 안 나온다. 목표에 `InQuad`(가속 → 하드 스톱)로 도착한 뒤, 목표에서 `recoil * sin(t·π)` 만큼 들어왔다 되돌아오는 짧은 트윈(0.1초)을 잇는다. `OutBack` 은 끝에서 넘어갔다 오는 것이라 반대다.

#### `RectMask2D` 는 하위 `Canvas` 를 클리핑하지 못한다

패널이 화면 밖으로 미끄러져 나가는 연출은 잘라 줄 뷰포트가 필요한데, 그 안의 패널이 `overrideSorting` 캔버스를 갖고 있으면 마스크가 안 먹는다. 선택지는 둘이다.

- 안쪽 패널의 `Canvas` 를 떼고 뷰포트 캔버스 하나가 정렬을 갖는다(하이어라키 순서로 앞뒤가 갈린다).
- 마스크를 포기하고 이동 거리를 줄인 뒤 알파로 마무리한다.

`Canvas` 를 떼면 `SetVisible` 을 `Canvas.enabled` 로 못 한다. `gameObject.SetActive` 로 바꾸면 `OnDisable` 이 도는데, 거기서 풀링 개체를 반납하고 있으면 전환할 때마다 내용이 사라진다. `CanvasGroup`(`alpha` + `blocksRaycasts`)으로 숨긴다.

예외: 마스크와 `overrideSorting` 캔버스가 같은 GameObject 면 먹는다. 위 경고는 마스크가 바깥 뷰포트에 있고 잘릴 패널이 그 아래에서 제 캔버스를 가진 경우다. `Canvas` + `RectMask2D` 를 한 몸에 달면 그 조건에 안 걸린다.
