---
층: 레퍼런스
tags: [계통/레퍼런스]
---

# 소드x스태프 튜토리얼 구조

상위: [[소드x스태프 분석]]

## 그래프 한 장 = 가이드 하나

가이드는 노드 그래프 에셋(`ScriptableConfig/Story/.../BasicGuide/*.asset`)이고 하나가 기능 하나를 가르친다. 시작 조건은 거의 다 「앞 가이드를 끝냈다」(`StoryCount >= 1`)라서 사슬로 이어진다. 레벨 조건은 한 번(클래스 id) 뿐이었다.

스킬 레벨업 가이드(`UpgradeSkill`)의 흐름:

1. 시작 조건: 첫 전투 가이드를 끝냄 + 장착 스킬이 레벨업 가능 + 저택에 있음 + 다른 안내 창이 다 닫힘
2. 아래 탭 `PublicBottomBar.CharacterTabItem` 이 켜질 때까지 기다림
3. 강제 클릭 `CharacterPanel.SkillBtn` → `SkillDetailDialogPanel.UpgradeBtn` → `SkillPromotePanel.LevelUpBtn`
4. 고정 보상 지급, 끝 표시

| 자주 쓰인 노드 | 수 | 하는 일 |
|---|---|---|
| Dialog | 70 | 대사 묶음 하나 띄우기 |
| Wait All No Tip Window Closed | 50 | 다른 팝업이 다 닫힐 때까지 기다림. 가이드끼리 겹치지 않게 하는 문 |
| Wait Window Opened, Wait Story UI Active | 51 | 대상 화면, 버튼이 실제로 켜질 때까지 기다림 |
| Click Btn | 35 | 대상 버튼만 눌리게 막고 강조 |
| Camera Drag | 24 | 맵 카메라를 목표로 끌어 보여 줌 |
| Get Fix Award | 10 | 가이드를 끝내면 주는 고정 보상 |

- 대상 UI 는 `창이름.요소이름` 문자열 하나로 가리킨다. 프리팹에서 그 요소가 스스로 이름을 등록한다(`Node Register Condition`).
- 같은 가이드 노드 안에 「이미 했으면 건너뜀」 조건(`Has No Wear Skill`, `Equip Skill Can Upgrade`)이 있어서 사용자가 먼저 해 버려도 안 막힌다.

## 진행 순서(로그)

| 회차 | 끝낸 가이드 |
|---|---|
| 첫 접속 | 전투 전 이야기, 첫 전투, 전투 뒤 이야기, 첫 이야기 |
| 둘째 접속, 3분 안 | 가구 수리, 첫 무기, 장비 착용, 스킬 장착, 맵 첫 진입, 맵 첫 전투, 카메라 끌기, 첫 임무 보상, 빈 스킬 칸 착용, 맵 추적, 빈 장비 칸 착용, 혼돈 첫 만남 둘 |
| 셋째 접속, 30초 안 | 저택 귀환 해금, 침대 수리, 침대 가속, 장비 단련 |
| 이번 회차 | 스킬 레벨업(Lv.4 까지) |

한 가이드가 5초~40초다. 기능 하나에 클릭 두세 번이고 바로 다음 가이드가 붙는다.
