---
층: 방법
tags: [계통/도구, 계통/밸런스]
상태: 확정
갱신: 2026-11-19
---

# CD 밸런스 봇 올리는 법

상위: [[CD 쓰는 법]]

- `.cs.txt` 본문을 `public static class QaRun { public static string Run() { 본문 } }` 로 감싸 execute_code 안에서 컴파일한다.
- 컴파일러는 로드된 어셈블리 가운데 이름이 `System` 인 것의 `Microsoft.CSharp.CSharpCodeProvider` 를 쓴다. 다른 것을 쓰면 PlatformNotSupported 가 난다.
- 참조는 Assembly-CSharp, UnityEngine, UnityEngine.CoreModule, UnityEditor, UnityEditor.CoreModule, netstandard, System.Core, System 만 넣는다. 흐름 훅처럼 UI 를 만지는 파일은 `UnityEngine.*` 모듈 전부(UIModule, ScreenCaptureModule 등)와 Unity.TextMeshPro 를 더 넣어야 컴파일된다.
- 본문 안의 로그 경로(`runs/`)는 그 세션의 스크래치패드로 바꾼다.
- `CSharpCodeProvider`, `CompilerParameters` 는 코드에 직접 쓰지 않고 로드된 어셈블리에서 찾은 타입으로 리플렉션 생성한다. 직접 쓰거나 참조에 mscorlib 를 넣으면 「defined multiple times」 가 난다. 어셈블리를 전부 넣으면 mono 명령줄이 「파일 이름이 너무 깁니다」 로 터진다.
- 만든 타입과 상태는 `AppDomain.CurrentDomain.SetData` 에 두고 다음 호출에서 `GetData` 로 읽는다. 다시 컴파일하기 전에 `EditorApplication.update` 호출 목록에서 같은 이름 타입의 대리자를 지운다. 끝난 훅은 `dom.SetData(훅 이름, null)` 까지 해야 한다. `turbo` 가 이름으로 훅을 다시 불러 끝난 뒤에도 기록을 덧쓴다.
- Play 진입은 도메인을 다시 올려 AppDomain 일감(`qa_jobs`)이 지워진다. 일감은 Play 뒤에 넣는다. 겹쳐 도는 것은 [[CD MCP 시간 초과 뒤 같은 명령이 여러 번 돌아 값이 거듭 곱해지고 Play 가 다시 켜진다]] 대로 막는다.
- `execute_code` 컴파일 오류는 조용히 지나가니 결과 문자열을 꼭 본다. enum 은 `Game` 네임스페이스다(`Game.AugmentKindType`, `Game.DataLoader` 아님).
- 하네스는 Unity 창이 뒤로 가면 초당 0.1 게임초까지 느려진다. PowerShell `SetForegroundWindow` 로 앞에 두고 기다린다. 이미지를 읽는 동안에도 포커스가 빠진다.
