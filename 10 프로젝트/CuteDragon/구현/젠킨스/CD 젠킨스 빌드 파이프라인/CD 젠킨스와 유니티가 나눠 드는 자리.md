---
층: 방법
tags: [계통/빌드]
상태: 진행
갱신: 2026-10-08
---

# CD 젠킨스와 유니티가 나눠 드는 자리

상위: [[CD 젠킨스 빌드 파이프라인]]

파이프라인은 무엇을 어떤 값으로 부를지만 정하고, 실제 빌드는 유니티가 든다. 경계는 명령줄 인자다.

```
-executeMethod BuildProcessor.BuildAndroid
-buildVersion -buildNum -buildType -enableAab -enableDev -enableCheat -enableLive -enableDeepProfiling -outputFileName -outputPath
```

`BuildProcessor` 는 Addressables 를 먼저 굽고 키스토어를 환경변수에서 받는다. 인자의 뜻은 [[CD 빌드 인자]] 가 든다.
