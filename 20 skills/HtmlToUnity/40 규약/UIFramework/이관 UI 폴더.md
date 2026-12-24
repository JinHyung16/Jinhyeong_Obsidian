---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# 이관 UI 폴더

상위: [UIFramework](UIFramework.md)

## 요약

- UI 공용 코드는 `Assets/Scripts/UI/` 에 둔다. 게임 폴더 밖이다. 없으면 만든다.
- 기본 구성이다. 이름보다 역할이 맞으면 된다.
- `Scroll/` 과 `Graph/` 는 최소 세트가 아니다.

## 규칙

- #강제 [원칙 R15](HtmlToUnity%20원칙.md#R15) `CLAUDE.md` 에 폴더 규칙이 있으면 그쪽이 우선한다.
- `Scroll/` 과 `Graph/` 는 그 화면이 실제로 나올 때 만드는 것이 기본이다 ([GameFramework 최소 세트](GameFramework%20최소%20세트.md)).

## 설계

```
Assets/Scripts/UI/               (없으면 만든다 · 공용 — 게임 폴더 밖)
├─ BaseComponent.cs              Transform/RectTransform 캐시
├─ Window/
│   ├─ BaseWindow.cs   IBaseWindow.cs   WindowType.cs   WindowStateType.cs
│   ├─ WindowKey.cs                     창 식별자 (경로)
│   ├─ WindowManagement.cs              싱글턴 — UI 루트·카메라·전체 스택
│   ├─ WindowRegistry.cs / WindowController.cs / WindowFactory.cs
│   ├─ BaseManagement.cs                콘텐츠별 Management 베이스
│   └─ Singleton/                       MonoSingleton 류
├─ Prefab/
│   ├─ PrefabAuto.cs  PrefabLoader.cs  PrefabPoolCore.cs  IPoolable.cs
├─ Scroll/                       셀 재활용 (RecyclableVerticalScroll · RecyclableViewer …)
├─ Fx/                           UI 움직임 최소 세트 — 배율 몫을 곱하는 스택 + 펄스·호버·상태 (「UI 연출」)
└─ Graph/                        대량 노드 그래프 (NodeGraphView — 노드 수천 개를 메시로)
```
