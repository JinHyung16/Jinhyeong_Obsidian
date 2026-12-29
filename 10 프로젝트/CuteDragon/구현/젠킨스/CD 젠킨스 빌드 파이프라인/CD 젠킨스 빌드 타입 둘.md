---
층: 방법
tags: [계통/빌드]
상태: 진행
갱신: 2026-10-08
---

# CD 젠킨스 빌드 타입 둘

상위: [[CD 젠킨스 빌드 파이프라인]]

잡 파라미터 `BuildType` 이 Dev 와 Live 중 하나를 고른다. 기본은 Dev 다. 나머지 칸은 타입에 따라 쓰이거나 무시된다. 켜면 안 되는 조합을 에러로 막는 대신 안 맞는 칸을 무시해서 조합 자체가 안 생긴다.

| 타입 | 산출물 | 서버 | 쓰는 칸 |
|---|---|---|---|
| Dev | APK 하나 | DEV, Development Build | `Cheat` 켬 또는 끔. `EnableDeepProfiling` |
| Live | 치트 없는 APK | SERVICE | `AlsoAab` 켬이면 같은 이름의 aab 도 나온다 |

Dev 에서 `AlsoAab` 는 무시되고, Live 에서 `Cheat` 와 `EnableDeepProfiling` 은 무시된다. 슬랙 입력 창은 빌드 타입을 라디오로 고르면 해당 타입의 칸만 보여 준다.

유니티는 한 번에 한 형식만 만들어서 `BuildProcessor` 가 APK 를 먼저, aab 를 다음에 굽는다. 어드레서블은 한 번만 굽는다.
