---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# GameInitialize 만들기

상위: [GameFramework - 초기화](GameFramework%20-%20초기화.md)

## 요약

- `GameInitialize` 는 순서의 유일한 출처다.
- 기본으로 Manager · Management 의 생성 순서를 `GameInitialize` 한 곳이 정하고, 둘은 `Awake` 에서 자기초기화하지 않는다.
- 이유: 순서가 Unity 에 맡겨지면 Manager 가 없는 시점에 Management 가 깨어난다.

## 규칙

- 프리팹에 붙는 View·Visual·프레임워크 컴포넌트는 자기 `Awake` 로 자기 참조를 캐시해도 된다. 순서 의존이 아니다.

## 설계

```csharp
public class GameInitialize : MonoBehaviour
{
    [Header("Camera")]  [SerializeField] Camera _mainCamera;  [SerializeField] Camera _uiCamera;
    [Header("Root")]    [SerializeField] Transform _uiRoot, _objectRoot, _managerRoot, _managementRoot;
    [Header("Loading")] [SerializeField] LoadingWindow _loadingWindow;

    private async void Awake() => await InitAsync(_cts.Token);

    private async Task InitAsync(CancellationToken ct)
    {
        BindUIEnvironment();                                  // ① UI 루트·카메라를 WindowManagement 에 넘긴다
        await DataManager.Instance.InitializeAsync(ct);       // ② 데이터
        await LoadImmediateArtAsync(ct);                      // ③ 첫 화면 아트만 (프로바이더 이름은 프로젝트가 정한다)
        await WaitStartRequestedAsync();                      // ④ 시작 버튼·인트로 게이트 — 사람 입력을 기다린다
        CreateManagers();                                     // ⑤ 로직 (GameManager.Bootstrap)
        CreateManagements();                                  // ⑥ UI 조종자 (Manager 를 곧바로 읽는다)
        GameManager.Instance.GameFlow.ChangeScreen(GameScreenType.Lobby);   // ⑦ 첫 화면
        PreloadRemainingArt(ct);                              // ⑧ 나머지 아트는 화면을 띄운 뒤 (await 하지 않는다)
    }
}
```
