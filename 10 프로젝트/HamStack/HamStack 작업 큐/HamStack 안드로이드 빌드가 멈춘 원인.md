---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 안드로이드 빌드가 멈춘 원인

상위: [[HamStack 작업 큐]]

2026-12-21.

- 에디터 안 빌드가 빌드 도중 뜨는 모달 대화상자에서 입력을 기다려 멈췄다. 세 가지: 「Scene(s) Have Been Modified」(씬 수정 상태), 「Enable Android Auto-resolution?」(HamStack 에 `GooglePlayServices.PromptBeforeAutoResolution=False` 가 없었음 → CuteDragon 의 `ProjectSettings/GvhProjectSettings.xml` 복사로 해결), 「mainTemplate.gradle needs to be updated!」(구글 플레이 게임즈가 넣은 Plugins/Android 템플릿이 Unity 6.3 기준 낡음 → Update 로 갱신됨).
- 해결 뒤 빌드는 약 1분 30초 안에 성공. 남은 알림 「Google Play Games not configured!」은 앱 ID 미입력 때문이며 빌드는 막지 않음.
- 구글 플레이 게임즈 로그인과 저장은 앱 ID 입력 뒤 기기에서 확인해야 함(미측정).
