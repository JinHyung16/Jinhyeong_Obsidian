---
tags: [계통/UI]
---

# UI 연출 컴포넌트

상위: [[UI 트윈]]

연출은 소유한 Window/Panel/Component 가 건다. 대상은 그 스크립트의 `[SerializeField]`, 수치는 데이터가 들고, 표시 시점에 걸고 `Close()` 에서 끊는다.

- 프리팹에 붙이는 연출 컴포넌트는 범용 하나만 둔다. 창이나 오브젝트에 붙는 반복 연출(팝, 밀어 올리기, 손가락 탭 등)을 타입으로 고르고 `PlayOpen()`, `PlayClose()` 로 부른다. 연출 본문과 수치는 MonoBehaviour 가 아닌 `[Serializable]` 클립 클래스가 든다.
- 여러 대상이 짝지어 움직이는 연출은 범용 컴포넌트에 맡기지 않고 소유 스크립트가 건다.
- `Update` 로 도는 연출 전용 MonoBehaviour(스핀, 점멸, 펄스)를 새로 만들지 않는다.
- 접기 연출(높이 0↔내용)에서 자식을 `SetActive(false)` 로 끄지 않는다. 내용 높이를 못 재서 한 프레임에 튀고 형제도 튄다. 부모 레이아웃이 매 프레임 재분배하는 것이 연출의 본체다. 높이 측정은 `LayoutElement` 를 잠깐 끄고 `ForceRebuildLayoutImmediate` 후 읽는다.
