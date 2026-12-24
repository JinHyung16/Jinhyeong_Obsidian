---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# 폴더와 namespace 맞추기

상위: [규약 - 코드 컨벤션](규약%20-%20코드%20컨벤션.md)

코드의 루트 폴더는 `Assets/Scripts` 다. 시험 삼아 만들 때도 여기서 시작한다. `Prototype`, `Test`, `Temp` 같은 임시 이름으로 루트를 만들지 않는다. 나중에 옮기면 네임스페이스와 참조를 전부 고치게 된다. HTML 프로젝트까지 묶은 규칙은 [코드 루트 폴더는 Scripts](코드%20루트%20폴더는%20Scripts.md) 다.

```
Assets/Scripts/<시스템>/Runtime/*.cs   → <접두어>_<시스템>
Assets/Scripts/Editor/<시스템>/*.cs    → <접두어>_<시스템>.Editor
Assets/Scripts/<시스템>/<하위>/*.cs    → <접두어>_<시스템>.<하위>
```

새 시스템은 `Runtime/` 으로 시작한다. 에디터 전용 코드는 시스템 폴더에 나누지 않고 `Assets/Scripts/Editor/` 한 곳에 모은다. 몇 개 안 되면 그 안에 바로 두고, 많아지면 시스템별 하위 폴더로 나눈다. 역할이 갈리면 하위 폴더: 하위 폴더가 곧 하위 namespace 다.
