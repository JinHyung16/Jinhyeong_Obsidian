---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# GameFramework

GameInitialize, Manager, Management 로 초기화 순서를 한 곳에 고정한다.

## 문서

- [주입식 무작위 만들기](주입식%20무작위%20만들기.md)
- [게임 코드 폴더](게임%20코드%20폴더.md)
- [템플릿 잔재 치우기](템플릿%20잔재%20치우기.md)
- [CuteDragon 에서 가져올 것](CuteDragon%20에서%20가져올%20것.md)
- [이름 짓기와 씬 구성](이름%20짓기와%20씬%20구성.md)
- [GameFramework 최소 세트](GameFramework%20최소%20세트.md)
- [로컬 저장 만들기](로컬%20저장%20만들기.md)
- [공용으로 올리는 기준](공용으로%20올리는%20기준.md)
- [Manager 와 Management 가르기](Manager%20와%20Management%20가르기.md)
- [하네스에서 도는 코드 쓰기](하네스에서%20도는%20코드%20쓰기.md)
- [GameFlow 만들기](GameFlow%20만들기.md)
- [GameFramework 완료 체크리스트](GameFramework%20완료%20체크리스트.md)

## 노트 자리

- 방향 노트다. 기본값과 이유를 준다. 판단 대상이 아닌 것은 [원칙](HtmlToUnity%20원칙.md) 에만 있다.
- 상위는 [PD](PD.md) 다. 사용자는 [Transfer_Programmer](Transfer_Programmer.md) 다.
- 이 문서는 초기화 순서를 한 곳에 고정하는 기본 구조를 준다.
- 초기화 골격은 [GameFramework - 초기화](GameFramework%20-%20초기화.md), 설정 반영은 [GameFramework - 프로젝트 설정](GameFramework%20-%20프로젝트%20설정.md) 에 있다.

### 규칙

- 원본, 장르, 규모를 보고 더 나은 구조가 있으면 고른다. 고른 것과 이유를 확정표에 남긴다.

## 초기화

- HTML5 원본은 전역 상태와 함수 뭉치다. 그대로 옮기면 초기화 순서가 `Awake` 경합에 맡겨져 회차마다 다른 버그가 난다.
- 기본으로 Manager, Management 의 생성 순서를 `GameInitialize` 한 곳이 정한다.
- `GameManager` 하나가 `IGameUpdate` 목록을 돌린다. Manager 마다 Update 를 갖지 않는다.
- 골격과 코드는 [GameFramework - 초기화](GameFramework%20-%20초기화.md) 에 있다.

## 프로젝트 설정

- 확정표를 프로젝트 설정에 반영한다.
- 확정표의 답이 프로젝트 설정에 안 들어가면 확정하지 않은 것과 같다. 에디터에서는 잘 돌아 아무도 모른다.
- 저장소에 게임이 여럿이면 빌드 직전에 그 게임 것을 적용한다.
- 반영 표와 검사는 [GameFramework - 프로젝트 설정](GameFramework%20-%20프로젝트%20설정.md) 에 있다.
