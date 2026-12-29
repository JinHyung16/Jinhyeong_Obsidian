---
층: 결정
tags: [계통/UI, 계통/프레임워크]
상태: 확정
갱신: 2026-11-24
결정일: 2026-09-18
---

# UI 모션 클립

결론: UIMotion 은 타입으로 클립을 고르기만 하고, 연출 본문과 수치는 클립 클래스 파일이 든다.

## 무엇을 정했나

`UIMotion`(MonoBehaviour 하나)은 `UIMotionType` 으로 클립을 `switch` 로 고르고 부르기만 한다. 연출 본문과 수치는 `UIMotionClip` 을 상속한 평범한 `[Serializable]` 클래스가 파일 하나씩 든다(`Assets/Scripts/UIFramework/Motion/` 의 `PopMotionClip`, `SlideUpMotionClip`, `SlideSideMotionClip`, `FingerTapMotionClip`). 클립은 `TweenHandle` 을 돌려주고 `SetLink`, 닫기 완료는 `UIMotion` 이 붙인다. 닫기가 없는 클립(`FingerTap` 루프)은 `null` 을 돌려주고 `UIMotion` 이 곧바로 완료를 부른다.

손가락 탭 루프는 창 코드가 아니라 손가락 오브젝트의 `UIMotion`(`FingerTap`)이 든다. 창은 `PlayOpen()` 과 `Restore()` 만 부른다.

인스펙터(`UIMotionEditor`)는 현재 타입의 클립만 그리고 에디터 모드 미리보기를 든다. 미리보기는 런타임 코드를 고치지 않는다. `TweenManager` 가 에디터 모드에서 막히므로 숨긴 매니저를 리플렉션으로 꽂아 `Add` 만 받게 하고 핸들은 `EditorApplication.update` 에서 직접 `Tick` 한다.

## 무엇을 버렸나

- `UIMotion` 안의 `switch` 마다 연출 본문과 타입별 수치 필드를 늘어놓는 것. 타입이 늘 때마다 한 파일에 분기와 필드가 섞여 쌓였고, 닫기 분기가 타입을 한 번 더 판정했다.
- `[SerializeReference]` 로 클립 한 칸만 두는 것. 타입 enum 과 클립 인스턴스가 두 벌이 되어 갈릴 수 있고, 이미 붙은 프리팹 25장의 값이 `null` 로 떨어져 다시 구워야 했다. 지금은 타입별 필드가 다 직렬화되고 `_type` 이 하나를 고른다.
- 연출마다 MonoBehaviour(`UIFingerTap` 류). [[코드 연출 수단]] 이 이미 버린 것이다. 클립은 MonoBehaviour 가 아니다.

## 왜

같은 연출을 창이 아닌 오브젝트에 붙여 쓸 수 있어야 했다. 손가락 루프가 창 코드에 박혀 있으면 다른 창이 같은 손가락을 쓸 때 코드를 복사한다. Play 탐침에서 기존 프리팹의 열기, 닫기 값이 이전 식과 같았다.

[[코드 연출 수단]] 의 「연출은 소유 스크립트가 건다」 를 좁힌다. 창 전체, 한 오브젝트에 붙는 반복 연출은 `UIMotion` 클립이고, 창 안에서 여러 대상이 짝지어 움직이는 연출은 여전히 소유 스크립트가 건다.

## 뒤집으려면

클립이 오브젝트 하나(`_root`)로 안 닫히고 여러 대상을 짝지어 움직여야 하는 타입이 늘어나면 클립에 대상을 넘기는 모양이 무너진다. 그때는 그 연출을 소유 스크립트로 되돌린다.
