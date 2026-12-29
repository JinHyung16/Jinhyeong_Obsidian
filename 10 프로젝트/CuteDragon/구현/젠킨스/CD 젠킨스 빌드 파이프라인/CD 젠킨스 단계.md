---
층: 방법
tags: [계통/빌드]
상태: 진행
갱신: 2026-10-08
---

# CD 젠킨스 단계

상위: [[CD 젠킨스 빌드 파이프라인]]

| 단계 | 하는 일 |
|---|---|
| Preflight | 브랜치 값 검사, 유니티 실행 파일 확인, 원격에 그 브랜치가 있는지 확인, 산출물 이름 결정, `BuildOutput` 비우기 |
| Checkout | 사라진 브랜치 정리(`PruneStaleBranch`) 후 체크아웃, 커밋 해시와 제목 기록 |
| Import | 유니티를 Android 타깃으로 한 번 열어 임포트하고 `Assets/AddressableAssetsData` 를 되돌린다 |
| Build | 유니티를 배치 모드로 불러 `BuildProcessor.BuildAndroid` 실행 |
| Verify | 산출물이 있는지, 20MB 이상인지 |
| Deliver | 전달 폴더로 복사 |

각 단계가 시작할 때 콘솔에 `[단계] 이름` 을 찍는다. 긴 로그에서 어디까지 갔는지 이것으로 본다. 잡은 동시에 한 판만 돌고 제한 시간이 있다.
