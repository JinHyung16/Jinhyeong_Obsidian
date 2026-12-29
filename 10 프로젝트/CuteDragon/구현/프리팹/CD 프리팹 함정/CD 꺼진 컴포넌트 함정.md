---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-28
---

# CD 꺼진 컴포넌트 함정

상위: [[CD 프리팹 함정]]

「배선은 다 맞는데 안 움직인다」의 실체

버튼 줄의 `HorizontalLayoutGroup` 이 `enabled = false` 라 자식 폭이 안 갈렸고, 같은 프리팹의 아이콘 `Image.enabled = false` 라 아이콘이 처음부터 한 번도 안 그려지고 있었다.
`[SerializeField]` 미연결 0, 스프라이트 null 0, 콘솔 0, `dotnet build` 0 이라 전수 검사가 전부 통과했다.

왜 안 잡히나. 우리가 도는 검사는 「참조가 비었나」와 「GameObject 가 꺼졌나」다.
컴포넌트 체크박스는 둘 중 어느 쪽도 아니다. 인스펙터에서도 이름 왼쪽 작은 네모 하나라 눈에 안 띈다.
`LayoutRebuilder` 는 `StripDisabledBehavioursFromList` 로 꺼진 컨트롤러를 말없이 건너뛰므로
「리빌드했는데 값이 안 바뀐다」로만 보인다 (직접 `SetLayoutHorizontal()` 을 부르면 되어서 더 헷갈린다).

막는 장치. 프리팹을 만졌으면 `[SerializeField]` 미연결과 같은 패스에서 꺼진 것도 센다.

```csharp
foreach (var b in go.GetComponentsInChildren<Behaviour>(true))
    if (b != null && !b.enabled) Log(b.GetType().Name + " @ " + Path(b.transform));
foreach (var t in go.GetComponentsInChildren<Transform>(true))
    if (!t.gameObject.activeSelf) Log("INACTIVE GO @ " + Path(t));
```

꺼진 `GameObject` 는 의도일 때가 많다(아이콘 없는 버튼의 `Icon`). 꺼진 컴포넌트는 거의 항상 사고다.
둘을 갈라서 읽는다.
