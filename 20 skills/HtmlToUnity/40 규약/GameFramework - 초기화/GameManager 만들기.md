---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# GameManager 만들기

상위: [GameFramework - 초기화](GameFramework%20-%20초기화.md)

## 요약

- `GameManager` 가 Manager 를 소유하고 등록 순서가 의존 순서다.
- Update 를 Manager 마다 갖지 않는다. `GameManager` 하나가 `IGameUpdate` 목록을 돌린다.
- 이유: Manager 마다 MonoBehaviour 를 붙이면 호출 순서가 Unity 에 넘어가 원본의 「한 루프 안에서 이 순서로」가 깨진다.

## 규칙

- 매니저 프로퍼티는 전부 `~Mgr` 접미다.
- dt 클램프는 루프를 돌리는 쪽 한 곳(`GameManager` 상수)에 두는 것이 기본이다. 이유: 두 곳에 있으면 한쪽이 낡는다.

## 설계

```csharp
public class GameManager : MonoSingleton<GameManager>
{
    private const float MaxDeltaTime = 0.033f;   // 원본 dt 클램프와 같은 값 — 클램프는 여기 한 곳

    public GameFlow GameFlow { get; private set; }
    public SaveManager SaveMgr { get; private set; }
    public StatManager StatMgr { get; private set; }
    public CombatManager CombatMgr { get; private set; }
    // 매니저 프로퍼티는 전부 ~Mgr 접미

    private List<BaseManager> _managers = new List<BaseManager>(16);
    private List<IGameUpdate> _updatables = new List<IGameUpdate>(8);

    public void Bootstrap()
    {
        if (IsBootstrapped)
        {
            return;
        }
        GameFlow = new GameFlow();

        SaveMgr   = Register(new SaveManager());     // 등록 순서 = 의존 순서
        StatMgr   = Register(new StatManager());
        CombatMgr = Register(new CombatManager());

        for(int i = 0; i < _managers.Count; ++i)
        {
            _managers[i].Initialize();
        }
        IsBootstrapped = true;
    }

    private T Register<T>(T m) where T : BaseManager
    {
        _managers.Add(m);
        if (m is IGameUpdate u)
        {
            _updatables.Add(u);
        }
        return m;
    }

    private void Update()
    {
        if (!IsBootstrapped)
        {
            return;
        }
        float dt = Time.deltaTime;
        for(int i = 0; i < _updatables.Count; ++i)
        {
            _updatables[i].OnUpdate(dt);
        }
    }
}
```
