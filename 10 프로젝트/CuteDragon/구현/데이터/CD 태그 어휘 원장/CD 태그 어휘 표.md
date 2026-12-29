---
층: 방법
tags: [계통/액션스크립트]
상태: 확정
갱신: 2026-09-07
---

# CD 태그 어휘 표

상위: [[CD 태그 어휘 원장]]

진실 소스는 C# 이다. 태그가 실제로 도는 곳 바로 옆에 정의가 있어야 둘이 어긋나지 않는다.

```
C#   Assets/Scripts/ActionScript/TagCategory/**   태그를 늘리는 곳. 여기만 만진다
     (파서, 검사기는 이 클래스를 직접 읽는다. 원장 JSON 을 거치지 않는다)
  ↓  컴파일이 끝나면 자동 (TagVocabularyAutoGenerator)
     _DataExporter/ActionScript/Pipeline/Vocabulary/*.tags.json         VS Code 자동완성 전용. 게임, 파서는 안 읽는다
  ↓  node Tools/gen-docs.js, gen-reference.js
     문법서.md, 태그사전.html                    기획이 읽는다
```

메뉴를 손으로 누를 일이 없다. `[DidReloadScripts]` 가 컴파일 직후 원장을 맞추고, 내용이 같으면 파일을 쓰지 않는다. 출력이 `Assets/` 밖이라 임포트가 안 돌아 루프도 없다. `Tools/ActionScript/Generate Tags` 메뉴는 손으로 확인할 때만 남겨 뒀다. 정의의 모양은 `TagCategory/Move/LinearTag.cs` 가 보여 준다.

- `In`(올 자리, 코드는 `InArray`)이 제일 중요하다. 없으면 어디서 치든 태그 전부가 뜨는데 그건 자동완성이 아니라 방해다.
- `Field` 가 JSON 필드 대응이다. 대응표를 코드에 두 벌 두지 않는다.
