---
층: 레퍼런스
tags: [계통/레퍼런스]
---

# 소드x스태프 열린 범위

상위: [[소드x스태프 분석]]

- 유니티 2022.3.57, YooAsset, HybridCLR. 그림, 프리팹, 스토리 그래프 번들(UnityFS)은 암호화가 없어 UnityPy 로 읽힌다.
- 표와 번역(`Assets/Config/`, `Language/ko/text.g.csv` 등) 125개 원시 파일은 `libjoyboxencrypt` 로 암호화돼 있고 NetEase HTProtect 도 붙어 있다. 규칙대로 깨지 않았다. 대사 글과 수치는 플레이 화면으로만 봤다.
- 튜토리얼 진행 순서는 게임이 남긴 로그(`data/files/Sandbox/Logs/`)의 `StoryEnd` 줄로 읽었다.

| 원본 | 무엇 |
|---|---|
| `APK/apk/` | base, UnityDataAssetPack, arm64, ko 분할 APK |
| `APK/data/files/` | 기기 외부 저장소 통째(내려받은 번들 2.5GB, 로그, 세이브) |
| `APK/index.tsv`, `APK/index_pack.tsv` | 에셋 경로와 번들 파일 대응. 뽑는 스크립트 `_도구/yoo_index.py` |
| `APK/storygraph_guide.txt` | 가이드 그래프 37개의 노드 이름과 대상 UI 경로. `_도구/yoo_storygraph.py` |
| `APK/out/Assets/Image/UI/Guide/` | 가이드 그림 14장. `_도구/yoo_export.py` |
