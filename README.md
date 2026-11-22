# Jinhyeong_Obsidian

게임을 만들 때 쓰는 개발 문서를 프로젝트별로 모아 둔 옵시디언 볼트입니다.

사람이 보는 메모가 아니라 **AI 에이전트가 읽고 따르는 작업 지시서**로 씁니다. 공정 · 규약 · 함정 · 장르 문법을 공용 볼트에 쌓아 두고, 새 게임은 기획서와 작업 큐만 새로 씁니다. 그래프 뷰로 링크가 적은 노드를 찾아, 아직 덜 채운 지식을 보강합니다.

> 논리와 구조, 문서마다 들어갈 내용은 제가 정하고, 파일 정리와 문장 다듬기는 AI에게 맡겼습니다.

## 볼트

| 볼트 | 성격 | 문서 | 시작점 |
|---|---|---|---|
| **Dev_Unity** | Unity 게임 개발 공용 공정 | 51 | [Dev_Unity 지도](Dev_Unity/00%20시작/Dev_Unity%20지도.md) |
| **HtmlToUnity** | HTML5 게임을 Unity로 옮기는 방법 | 90 | [지도](HtmlToUnity/00%20시작/지도.md) |
| **Dev_Unreal** | Unreal 개발 공용 지식 | 14 | [Dev_Unreal 지도](Dev_Unreal/00%20시작/Dev_Unreal%20지도.md) |
| **Unity_SlayerDog** | 프로젝트 문서 (기획서 · 스펙 · 작업 규칙 · 작업 큐) | 4 | [SlayerDog 기획서](Unity_SlayerDog/SlayerDog%20기획서.md) |
| **Unity_Dogfight** (작업명 Arenago) | 프로젝트 문서 (기획서 · 분석 · 스킬 · 작업 큐 · 시뮬) | 12 | [Dogfight 지도](Unity_Dogfight/README.md) |
| **Genre** | 장르별 퀄리티 기술 (내 코드 스타일) | - | [Genre 지도](Genre/지도.md) |

문서 160개가 링크 약 2,300개로 엮여 있습니다.

## Dev_Unity 구성

| 폴더 | 내용 |
|---|---|
| 00 시작 | [원칙](Dev_Unity/00%20시작/Dev_Unity%20원칙.md) · 개발 러너 · 문서 쓰는 법 |
| 10 단계 | 접수 → 설계 → 데이터 → 아트 → UI → 클라 → QA → 플레이, 8단계 공정 |
| 20 역할 | PD · 기획 · 아트 · 클라 |
| 30 분석 | [레퍼런스 해부](Dev_Unity/30%20분석/레퍼런스%20해부.md) |
| 40 규약 | UI · 데이터 · 뷰 · 아트 방향 · 최적화 · 코드 컨벤션 · 패키지 · 프리팹 · 플랫폼 |
| 50 양식 | CommonConfig · UI 프리팹 · 아트 생성기 · 하네스 |
| 60 함정 | 실제로 난 사고를 증상으로 찾는 [함정 색인](Dev_Unity/60%20함정/함정%20색인%20-%20개발.md) |
| 70 장르 | 덱빌딩 · 방치 · 서바이버 · 액션 · 타일 전략 · 퍼즐 [장르 문법](Dev_Unity/70%20장르/장르%20문법%20지도.md) |

## 원칙 하나

> **완료는 돌려서 잰 것만이다.** "구현했다 · 호출했다 · 파일이 있다"는 완료가 아니다. 미측정은 통과가 아니고, 못 잰 것은 `미측정(사유)`로 적는다.
>
> — [Dev_Unity 원칙](Dev_Unity/00%20시작/Dev_Unity%20원칙.md) D1

## 이 볼트로 만든 것

- [SlayerDog](https://github.com/JinHyung16/Unity_SlayerDog) — 개 영웅 10마리의 12분 뱀서류 (스팀 출시 예정)
- [Unity_Html5ToUnity](https://github.com/JinHyung16/Unity_Html5ToUnity) — HTML5 게임 4종을 Unity로 이관
- [UE5_RollBall](https://github.com/JinHyung16/UE5_RollBall) — 데이터 기반 스킬 그래프를 얹은 인크리멘탈 게임

## 보는 법

볼트 폴더 하나를 옵시디언에서 **Open folder as vault**로 엽니다. 그래프 뷰에서 노드가 크고 연결이 많은 곳이 자주 참조되는 지식이고, 외따로 떨어진 노드가 보강할 곳입니다.
