---
층: 방법
tags: [계통/빌드, 계통/최적화]
상태: 진행
갱신: 2026-10-07
---

# CD 빌드 인자

상위: [[CD 아틀라스와 빌드]]

| 인자 | 뜻 |
|---|---|
| `buildType` | `apk`(기본) 또는 `live`. `live` 면 `enableLive` 를 켠 것과 같다 |
| `enableLive` | SERVICE 배포 설정, 릴리즈 키스토어 강제. 끄면 DEV |
| `enableAab` | apk 에 이어 aab 도 굽는다. Live 에서만 된다 |
| `enableDev`, `enableCheat`, `enableDeepProfiling` | 개발 빌드, 치트 정의, 딥 프로파일링. Live 에 치트를 넣으면 실패한다 |
| `buildVersion`, `buildNum`, `outputFileName`, `outputPath` | 버전, 번호, 산출물 이름과 폴더 |

로그 한 줄로 확인한다. `[Build] <버전> b<번호> / deploy SERVICE / aab / dev False`. 스토어용인데 `deploy DEV` 면 잘못 들어간 것이다.

에디터 Build Settings 의 Build App Bundle 체크는 CI 에 아무 영향이 없다. `BuildProcessor` 가 매 빌드 `EditorUserBuildSettings.buildAppBundle` 을 덮는다.
