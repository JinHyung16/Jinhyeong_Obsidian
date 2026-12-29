---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD Open 과 Close 짝

상위: [[CD UI 프레임워크]]

`Open()` 했으면 `Close()` 가 있어야 한다.

모든 UI 는 `Open()`/`Close()` 쌍을 갖는다. 켜는 자리와 끄는 자리가 짝이 아니면 무엇이 살아 있는지 아무도 모른다. `SetActive` 로 가리는 것은 정리가 아니다.

`Close()` 가 해야 하는 것 넷.

1. 풀링 개체를 반납한다(`Release()`), 리스트, 그리드, 점 같은 동적 생성물 전부.
2. 트윈 핸들을 `Kill()` 한다. 안 죽인 트윈은 대상이 꺼져도 계속 돈다.
3. 상태를 초기값으로 되돌린다. 모드, 선택, 스크롤 위치, 시뮬레이션. 다음 `Open()` 이 지난번 잔상 위에서 시작하지 않게 한다.
4. 자식 UI 의 `Close()` 를 부른다. 부모가 닫히면 자식도 닫힌다.

`Open()` 은 그 반대다. 보이기, 자식 `Open()`, 초기 상태 적용. `Open()` 에서 초기 상태를 적용하지 않으면 프리팹에 그려 둔 모습과 코드의 기본값이 어긋나 첫 조작이 반대로 돈다.

```csharp
public void Close()
{
    KillSequence();
    _curMode = Mode.Default;
    _childPanel.Close();
    Hide();
}
```

`Close()` 를 부르는 곳은 소유자다. Window 는 `OnClose()` 에서 제 Panel 의 `Close()` 를 부른다. `BaseClose()` 가 `OnClose()` 를 반드시 태우므로 어느 경로로 닫혀도 짝이 맞는다.
