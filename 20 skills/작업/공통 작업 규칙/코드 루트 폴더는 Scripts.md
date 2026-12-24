---
층: 방법
tags: [계통/전체]
---

# 코드 루트 폴더는 Scripts

상위: [[공통 작업 규칙]]

직접 쓴 코드는 `Scripts` 폴더 하나에 모은다. 유니티 프로젝트와 HTML 프로젝트가 같다.

| 프로젝트 | 코드 루트 | 들어가는 것 |
|---|---|---|
| 유니티 | `Assets/Scripts/` | `.cs`. 나누는 법은 [[폴더와 namespace 맞추기]] |
| HTML | `<프로젝트>/Scripts/` | `.js`, `.ts`. `index.html` 은 프로젝트 루트에 둔다 |

- 이름은 첫 글자가 대문자인 `Scripts` 다. `scripts`, `src`, `js`, `Code`, `Prototype` 으로 만들지 않는다. 시험 삼아 만드는 것도 같다.
- 시스템별 폴더는 `Scripts/` 안에 만든다.
- 유니티의 에디터 전용 코드는 `Assets/Scripts/Editor/` 한 곳에 모은다. 쓰는 법은 [[에디터 스크립트 쓰기]].
- 외부 라이브러리와 빌드 결과물(`node_modules`, `dist`)은 직접 쓴 코드가 아니라 `Scripts/` 에 넣지 않는다.
- HTML 에서 부르는 경로도 대소문자를 맞춰 `Scripts/` 로 쓴다. 윈도우에서는 `scripts/` 로 적어도 열리지만, 대소문자를 가리는 서버에 올리면 파일을 못 찾는다.
