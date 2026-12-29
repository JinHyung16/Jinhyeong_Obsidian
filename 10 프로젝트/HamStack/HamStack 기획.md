---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 기획

햄스터가 서로 올라타고 업혀 가며 탑을 쌓아 해바라기씨에 닿는, 혼자 푸는 퍼즐이다. 세로 화면 모바일 게임이고 판은 1,000개다. 1,000판 뒤로는 901~1000판을 다시 돈다.

원본 HTML 게임의 기획을 옮기고, 이식하면서 더한 것을 합쳐 적었다. 원본 코드에서 읽은 값은 [[HamStack 원본 분석]], 원본과 달라진 점은 [[HamStack 원본과 다르게 둔 것]] 에 있다.

## 한 판

| 문서 | 내용 |
|---|---|
| [HamStack 한 판 규칙](HamStack%20기획/HamStack%20한%20판%20규칙.md) | 목표, 올라타기, 몸집 |
| [HamStack 조작](HamStack%20기획/HamStack%20조작.md) | 누르기, 꾹 누르기, 취소 |
| [HamStack 이기고 지는 때](HamStack%20기획/HamStack%20이기고%20지는%20때.md) | 승패 판정, 이유 말풍선, 결과 창, 이어 하기 |
| [HamStack 장치 일곱](HamStack%20기획/HamStack%20장치%20일곱.md) | 구멍, 터널, 버섯, 방석, 잠꾸러기, 금 간 그루터기, 도토리 |
| [HamStack 아이템 둘](HamStack%20기획/HamStack%20아이템%20둘.md) | 되감기, 업어 주기 |
| [HamStack 판 등급과 보상](HamStack%20기획/HamStack%20판%20등급과%20보상.md) | 보통, 어려움, 매우 어려움 |
| [HamStack 난이도 곡선](HamStack%20기획/HamStack%20난이도%20곡선.md) | 1,000판 구간별 길이와 최소 수 |
| [HamStack 길 모양](HamStack%20기획/HamStack%20길%20모양.md) | 판마다 길이 놓이는 다섯 모양 |
| [HamStack 도움말](HamStack%20기획/HamStack%20도움말.md) | 처음 만났을 때 한 번 나오는 말풍선 |
| [HamStack 판 연출](HamStack%20기획/HamStack%20판%20연출.md) | 뛰기, 착지, 잔치 |

## 판 밖

입구는 [HamStack 아웃게임](HamStack%20기획/HamStack%20아웃게임.md) 이다.

| 문서 | 내용 |
|---|---|
| [HamStack 화면 흐름](HamStack%20기획/HamStack%20아웃게임/HamStack%20화면%20흐름.md) | 첫 화면부터 판까지, 창 목록 |
| [HamStack 로비](HamStack%20기획/HamStack%20아웃게임/HamStack%20로비.md) | 집이 곧 로비 |
| [HamStack 스테이지 지도](HamStack%20기획/HamStack%20아웃게임/HamStack%20스테이지%20지도.md) | 판 고르기, 깬 판 다시 하기 |
| [HamStack 행동력](HamStack%20기획/HamStack%20아웃게임/HamStack%20행동력.md) | 드는 양, 차는 속도, 채우는 길 |
| [HamStack 프로필 레벨](HamStack%20기획/HamStack%20아웃게임/HamStack%20프로필%20레벨.md) | 경험치, 최대 행동력 |
| [HamStack 집 꾸미기](HamStack%20기획/HamStack%20아웃게임/HamStack%20집%20꾸미기.md) | 씨앗, 가구 짓기, 가구 색 |
| [HamStack 방과 가구 표](HamStack%20기획/HamStack%20아웃게임/HamStack%20방과%20가구%20표.md) | 방 20개, 가구 100개 |
| [HamStack 햄스터 모으기](HamStack%20기획/HamStack%20아웃게임/HamStack%20햄스터%20모으기.md) | 34종과 얻는 곳, 갈아입기 |
| [HamStack 골드와 상품](HamStack%20기획/HamStack%20아웃게임/HamStack%20골드와%20상품.md) | 골드가 들고 나는 곳, 상품 7종 |
| [HamStack 계정과 저장](HamStack%20기획/HamStack%20아웃게임/HamStack%20계정과%20저장.md) | 게스트, 구글 로그인, 초기화 |

## 레퍼런스와 바꾼 것

- 참고: 보드게임 Camel Up. 같은 칸에 서면 올라타고, 밑의 말이 움직이면 위에 탄 말도 함께 간다.
- 낙타 대신 햄스터. 주사위와 내기 없음, 뛰는 칸 수는 햄스터 배에 적힘.
- 경주가 아니라 혼자 푸는 퍼즐. 모두 한자리(해바라기 밑)에 쌓아야 이긴다.
- 몸집이 있다. 큰 햄스터는 작은 햄스터 위에 못 탄다.
