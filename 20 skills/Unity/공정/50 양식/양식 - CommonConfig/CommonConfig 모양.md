---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# CommonConfig 모양

상위: [양식 - CommonConfig](양식%20-%20CommonConfig.md)

```csharp
[예시]
namespace <접두어>_Common
{
    public static class CommonConfig
    {
        public static class UI      { … }   // 3·6행
        public static class View    { … }   // 2행
        public static class Budget  { … }   // 4행
        public static class Input   { … }   // 8행
        public static class Audio   { … }
        public static class Save    { … }   // 11행
        // ── 여기부터 게임 고유 (Player · Enemy · Skill · Run …) ──
    }
}
```

- 값은 `const` 또는 `static readonly` 가 기본이다. 이유: `[SerializeField]` 로 흩뿌린 인스펙터 값은 씬마다 다른 값이 된다.
- 필수 절 6개는 이름을 그대로 둔다. 이유: 감사가 이름으로 찾는다.
- 절 안의 키는 `PascalCase`, 단위를 이름에 넣는다 (`HitInvulnerabilitySec`, `MaxAlive`, `ReferenceResolution`)
