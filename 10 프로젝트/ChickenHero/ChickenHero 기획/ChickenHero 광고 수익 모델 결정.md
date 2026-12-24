---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# ChickenHero 광고 수익 모델 결정

상위: [[ChickenHero 기획]]

2026-12-17 결정: 광고 BM으로 교체.

기획서의 다이아 BM 내용은 이 문서가 대신한다.

> 2026-12-24 결정: 유료 상품 없이 광고만 켜고 낸다. 상품을 팔면 플레이 스토어에 집 주소 전체가 공개되기 때문이다.
> - 저절로 뜨는 광고는 없다. 3판마다 뜨던 전면 광고를 뺐고 배너도 넣지 않는다. 유저가 눌러서 보는 보상형만 둔다.
> - 스위치는 `Assets/Scripts/Release.cs`. `Monetized` 는 광고(켬), `Selling` 은 유료 상품(끔).
> - `Selling` 을 끄면 상품, 우편, 설정(구매 복원)이 숨고 AAB 에서 결제 권한이 빠진다.
> - 팔려면 집이 아닌 주소로 사업자 등록과 판매자 계정을 만든 뒤 `Selling` 을 켠다. 상품은 [[ChickenHero 상품 5종 결정]].

2026-12-23 결정: 첫 출시는 결제와 광고를 끄고 순수 플레이만 낸다.

- 스위치는 `Assets/Scripts/Release.cs` 의 `Monetized`. 켜면 아래 BM 이 돌아온다.
- 꺼진 동안 광고 보상(골드, 행동력, 축복, 부활, 골드 2배, 열쇠)은 하루 횟수 제한 그대로 무료다.
- 우편, 설정, 광고 제거 버튼은 숨긴다. AAB 에서 광고 ID 와 결제 권한도 빠진다.
- 켤 때는 `remove_ads` 등록, 광고 포함 표시, 광고 ID 신고, app-ads.txt 를 함께 한다.

- BM은 광고 제거(`remove_ads`, 비소모성) 하나. 다이아와 유료 상품은 삭제.
- AdMob 보상형(골드, 행동력, 부활). 전면(전투 3판마다)은 2026-12-24 에 뺐다. 광고 제거 구매자는 보상을 바로 받는다(하루 횟수 제한은 같다).
- 행동력 30, 출격 5, 6분에 1 회복. 골드로 충전 가능.
- 골드로 닭 12종(보유 수만큼 자동 수입)과 농장 장식 8종 구매.
- 서버와 DB 서버는 두지 않는다. 저장은 기기(PlayerPrefs).

## 데이터

- 원본은 Drive 루트의 `GameData` 폴더 스프레드시트. 유니티 `Ctrl+G` 가 `Assets/Resources/GameData/*.json` 을 만든다. Drive 에 없는 표만 `GameData_Seed/*.csv` 로 생성하고 기존 시트는 덮지 않는다.
- 표: ConstantData, StageData, CardData, ChickenData, DecorData.
- 인증: `Tools/GameData/Google Sheet Settings` 에서 Client Secret 을 PC마다 한 번 입력.

## UI

- UGUI 프리팹(`Assets/Resources/UI`). 모양의 진실 소스는 프리팹이고 코드는 값과 상태만 넣는다(Cute Dragon 프리팹 규약 방식).

## 아트

- 방향(2026-12-17 사용자 확정): 북미 캐주얼 카툰. 배경도 캐릭터와 같은 규칙(굵은 외곽선, 단색 면, 둥근 형태)이어야 한다. 회화풍 배경은 탈락. 배경 2장은 코드로 그렸다.
- ComfyUI 로 새로 뽑을 예정. `Assets/Art/<묶음>/<표의 sprite 이름>.png` 를 넣으면 교체된다.

## 출시 전 남은 것

- [x] Drive 인증 후 Ctrl+G (표 5개 생성, 2026-12-17)
- [x] AdMob 앱 ID와 보상형 광고 단위 적용 (개발 빌드는 테스트 광고)
- [x] 북미 캐주얼 카툰풍으로 배경 2장, 주인공, 적(여우·늑대), 닭, 농장 그림을 ComfyUI(sd_xl_base_1.0)로 생성해 Assets/Resources/Art 에 적용
- [ ] Play Console: `remove_ads` 등록, 광고 포함 표시, 데이터 보안 양식
- [ ] 빌드와 폰 테스트 (GPGS, IAP, AdMob 동시 포함 빌드는 아직 안 해 봄)
