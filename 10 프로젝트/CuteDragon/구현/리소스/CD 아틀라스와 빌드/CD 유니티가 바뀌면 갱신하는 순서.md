---
층: 방법
tags: [계통/빌드, 계통/최적화]
상태: 진행
갱신: 2026-10-07
---

# CD 유니티가 바뀌면 갱신하는 순서

상위: [[CD 아틀라스와 빌드]]

에디터 버전을 올리거나 새 포맷이 보이면 아래를 돈다.

| 확인할 것 | 어디서 | 왜 |
|---|---|---|
| 지원 텍스처 포맷과 권장값이 바뀌었나 | 유니티 매뉴얼의 현재 LTS 「Texture compression formats for platform」 | 권장, 비권장, 폐기가 버전마다 갈린다. 외운 값을 쓰지 않는다 |
| 아틀라스 API 가 옮겨졌나 | `SpriteAtlasImporter` / `SpriteAtlasAsset` 의 프로퍼티 경로 | V1→V2 에서 이미 한 번 옮겼다. 인스펙터에 보이는 곳과 실제 저장 위치가 다를 수 있다 |
| Addressables 압축 옵션이 늘었나 | 그룹의 `BundledAssetGroupSchema.Compression` | 로컬 그룹은 LZ4 가 기본이다. LZMA 는 첫 실행에 기기에서 재압축한다 |
| 배포 단위를 쪼갤 수 있나 | AAB, Play Asset Delivery, texture streaming | 화질을 팔지 않고 다운로드를 줄이는 카드다. 화질을 파는 카드보다 먼저 쓴다 |
| 코드 크기 | `managedStrippingLevel`, `link.xml` | 리플렉션을 쓰는 모듈이 있으면 `link.xml` 없이 올리지 않는다 |

판단 순서는 늘 같다. ① 화질 손실 0 인 카드부터(빌드 설정, 중복 제거, 불필요한 밉맵) → ② 그다음 포맷(블록 크기) → ③ 마지막이 해상도다. ②③ 은 잰 값과 함께 [[CD 원칙]] 「결정 층」에 남긴다.
