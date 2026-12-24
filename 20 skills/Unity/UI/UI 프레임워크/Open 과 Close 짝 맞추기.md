---
tags: [계통/UI]
---

# Open 과 Close 짝 맞추기

상위: [[UI 프레임워크]]

Open() 했으면 Close() 가 있어야 한다.

켜는 자리와 끄는 자리가 짝이 아니면 무엇이 살아 있는지 알 수 없다. `SetActive` 로 가리는 것은 정리가 아니다.

`Close()` 가 할 일 넷.

1. 풀링 개체를 반납한다(리스트, 그리드, 점 등 동적 생성물 전부).
2. 트윈 핸들을 `Kill()` 한다.
3. 상태를 초기값으로 되돌린다(모드, 선택, 스크롤 위치, 시뮬레이션).
4. 자식 UI 의 `Close()` 를 부른다.

`Open()` 은 반대다. 보이기, 자식 `Open()`, 초기 상태 적용. 초기 상태를 적용하지 않으면 프리팹의 모습과 코드 기본값이 어긋나 첫 조작이 반대로 돈다.

```csharp
public void Close()
{
    KillSequence();
    _curMode = Mode.Default;
    _childPanel.Close();
    Hide();
}
```

`Close()` 는 소유자가 부른다. Window 는 `OnClose()` 에서 Panel 의 `Close()` 를 부르고, 베이스는 어느 경로로 닫혀도 `OnClose()` 를 태운다.
