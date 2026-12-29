# UI 요청

레퍼런스: 소드 x 스태프 (uibowl 2026-11, https://uibowl.io/game/%EC%86%8C%EB%93%9C%20x%20%EC%8A%A4%ED%83%9C%ED%94%84?date=2026-11). 이 게임의 로비, 소원 가챠, 타임 가챠폰 화면 느낌으로 우리 게임 UI 전체를 입힌다. 이 장은 GPT 에게 이미지 프롬프트를 짜 달라고 맡길 때 붙이는 요청서다.

## 레퍼런스에서 읽은 느낌

- 배경은 화면 전체를 채우는 풍경 일러다. 로비는 밤하늘과 분홍 벚나무, 여신상이 있는 풀밭이고 캐릭터는 아래쪽에 작게 선다. UI 판이 배경을 가리지 않고 위아래 가장자리에만 얹힌다.
- 상단 재화 줄은 작은 알약 칸 셋(보석, 금화, 스태미나)이 오른쪽 위에 모인다. 칸은 짙은 반투명 판에 얇은 금색 테두리이고 재화 아이콘이 왼쪽에 있다.
- 하단은 탭 아이콘 다섯이 가로로 나란하고 가운데 탭이 크게 솟는다. 지금 탭만 금빛으로 켜지고 알림은 작은 빨간 점이다.
- 버튼은 둥근 알약이다. 주 버튼은 연한 노란 바탕에 짙은 글자, 보조 버튼은 흰 바탕이다. 가격(재화 아이콘과 숫자)이 버튼 안에 같이 앉는다. 뒤로가기는 짙은 알약 안의 흰 화살표다.
- 가챠 화면은 가운데 큰 오브제(여신상, 유리 캡슐 기계)가 화면의 주인공이고 빛줄기가 위에서 내린다. 연출 화면은 판이 사라지고 구슬이 둥글게 늘어서며 빛난다.
- 색은 배경 일러가 크게 가져가고 UI 는 짙은 남색 반투명, 상아색, 금색 세 가지로 한 톤 차분하다. 글자는 두껍고 둥근 고딕이다.

## 우리 게임에 입힐 때 지키는 것

- 우리 정체성은 용과 엘피스다. 여신상 자리에는 엘피스 문장의 날개 두 장이나 용 소재(비늘, 용 결정, 용혈석)를 쓴다. 소드 x 스태프의 캐릭터, 로고, 글자를 베끼지 않는다. 느낌과 구성만 가져온다.
- 색은 [[UI 아이콘 제작]] 의 값을 따른다. 선 `#1C1C27`, 가장 밝은 빛 `#F9F3E3`, 하단 탭 막대 `#141F38`, 짙은 칸 `#3B4459`. 빨강은 적 공격 색이라 버튼과 아이콘 물체에 쓰지 않고 알림 점만 빨강이다.
- 화면 틀은 판 위에 UI 가 앉는 구조다. 이미지 한 장이 화면 전체가 되지 않는다. 배경, 판, 버튼, 아이콘이 따로 잘려 나와야 유니티에서 프리팹으로 조립된다.
- 기존에 그려 둔 그림은 망치지 않는다. 그 위에 맞춘다.

## 요청 목록

GPT 에게 아래 묶음마다 이미지 프롬프트를 하나씩 짜 달라고 한다. 묶음 하나가 이미지 한 장(판)이다.

### 묶음 1. 로비 전체 화면

- 세로 모바일 1080*2340. 밤 풀밭, 분홍 벚나무, 가운데 엘피스 문장 날개상, 아래쪽 캐릭터 자리 비움
- 상단 재화 줄 3칸, 오른쪽 위 작은 바로가기 둘, 하단 탭 막대 5칸(가운데 큰 탭, 켜진 탭 금빛)
- 중간 채팅, 퀘스트 한 줄 판 (글자는 비운다)

### 묶음 2. 가챠, 소환 화면

- 소환 화면: 위에서 빛줄기가 내리는 큰 오브제 하나가 중심. 아래에 알약 버튼 둘(1회, 10회, 가격 칸 포함)과 뒤로가기, 하단 탭 3칸(소환, 교환, 선물)
- 연출 화면: 판 없이 구슬(또는 용 알) 여섯이 둥글게 늘어서 빛나는 배경 한 장
- 결과 화면: 카드 넷이 가로로 놓이는 칸 틀과 등급별 테두리 색

### 묶음 3. 아이콘, 재화, 버튼 세트 (한 판에 4~6개)

- 재화 알약 칸(빈 틀) 3종, 재화 아이콘 셋(보석, 금화, 스태미나)
- 주 버튼, 보조 버튼, 뒤로가기 버튼, 알림 점, 가격 표시 칸
- 하단 탭 아이콘 5개(켜짐과 꺼짐 두 상태)

## GPT 에게 줄 말

```
Create image prompts for a mobile fantasy game UI, in the style of the game "Sword x Staff" lobby and gacha screens (soft painted background, dark translucent navy UI plates, thin gold borders, ivory highlights, round pill buttons, chunky rounded Korean sans-serif, light rays from above).
Our game is CuteDragon: dragon and winged-goddess motifs (two-wing crest, dragon scale, dragon crystal). Do not copy Sword x Staff characters, logo or text.
Palette: outline #1C1C27, brightest highlight #F9F3E3, bottom bar #141F38, dark slot #3B4459. No red except the small notification dot.
Output one prompt per set below. Each set must come out as separate cut-out parts (background, plates, buttons, icons) with transparent background, no text, so they can be assembled in Unity. Portrait 1080x2340 for full screens, 256x256 per icon.
Sets: (묶음 1, 2, 3 의 항목을 그대로 붙인다)
```

관련: [[UI 아이콘 제작]], [[CD 아트 요청 목록]]
