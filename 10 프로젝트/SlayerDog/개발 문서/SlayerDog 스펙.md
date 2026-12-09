# 스펙 — 현재

게임 내용(캐릭터 · 맵 · 적 · 성장 · 밸런싱 목표)은 볼트 `10 프로젝트/SlayerDog/SlayerDog 기획서.md` 한 곳에 있다. 여기는 빌드 · 기술 확정값만 둔다.

## 확정표

| # | 항목 | 값 |
|---|---|---|
| 1 | 제목 | SlayerDog |
| 2 | 장르 | 2D 서바이버(뱀서류), 12라운드 × 60초 |
| 3 | 플랫폼 | 스팀 PC 싱글, 기준 해상도 1280×720 |
| 4 | 뷰 | XZ 평면 월드 + 오쏘그래픽 쿼터뷰(크기 8.85), 스프라이트 빌보드 |
| 5 | 조작 | 키보드 이동, 자동 발동 · 자동 조준 |
| 6 | 그림 | 도트, 아래 도트 규격 |
| 7 | 콘텐츠 규모 | 캐릭터 10 · 맵 10 · 맵마다 적 5 + 보스 1 |
| 8 | 온라인 | 없음. 스팀 업적 · 클라우드 세이브 |

## 빌드 설정

| 키 | 값 |
|---|---|
| companyName | JinHyung |
| productName | SlayerDog |
| Standalone applicationIdentifier | com.jinhyung.slayerdog |
| 저장소 | https://github.com/JinHyung16/Unity_SlayerDog |

## 도트 규격

| 항목 | 값 |
|---|---|
| 엔진 | `_DataExporter/tools/pixkit.py` — 소품 · 물건형 이펙트 · 픽업이 같이 쓴다 (캐릭터 · 적은 ComfyUI 원화, 아래 콘텐츠 연결) |
| 캔버스 | 64 도트 = 2 유닛. 바닥선 y 61. 큰 소품은 Fig(k) 로 같은 도트 밀도로 키운다 (나무 2배) |
| 출력 | 최근접 ×4 확대 → Bilinear + 밉맵, PPU 128 (`_art_scale.json` 배율 4) |
| 칠 | 부위 단색 + 자동 3단 명암(오른쪽 아래 그늘 · 왼쪽 위 빛) + 1도트 동색 외곽선 |
| 피벗 | dog_ · mob_ 발밑 3/64, deco_ 바닥선(3 도트 × 배율 / 높이) |

## 콘텐츠 연결

| 무엇 | 생성기 | 출력 | 묶는 곳 |
|---|---|---|---|
| 캐릭터 10 | comfy_dot_heroes.py(ComfyUI 워크플로우 `2d_Dot_SD_DogHero_3View` 원화) → build_dot_heroes.py, 걷기 2프레임 | `Sprites/dog_<키>_*` · `Resources/Lobby/portrait_<키>` | Art2DBuilder.HeroKeys = RunSelection.Heroes 순서 = Part.owner |
| 고유 공격 · 무기 · 맵 표 | gen_slayer.js → export.js | `GameData/Skill/*` · `Tables/map` | SkillRegistry · MapRegistry |
| 맵 바닥 · 소품 10 | build_stage.py | `Stage/<맵키>/tile_stage_1~4 · deco_*` | Art2DBuilder → `obj_ground_<맵키>` = Map.groundKey |
| 맵 보스 10 | comfy_dot_monsters.py(ComfyUI 워크플로우 `2d_Dot_SD_Monster_3View` 원화) → build_dot_monsters.py | `Sprites/mob_<맵키>_boss_*` | 적 타입 boss 하나 + 맵 스킨. 패턴 = Tables/map bossSkills (gen_slayer.js BOSS_SKILLS) → Enemy.MarkAsBoss 가 장착 |
| 맵 적 스킨 50 | comfy_dot_monsters.py(ComfyUI 워크플로우 `2d_Dot_SD_Monster_3View` 원화) → build_dot_monsters.py (앞 · 뒤 · 옆 걷기 2프레임 + 죽음 2프레임) | `Sprites/mob_<맵키>_<역할>_*` | SpriteSetLibrary 키 `<맵키>:<역할>`, Enemy.ApplyType 이 지금 맵 먼저. 죽으면 DeathFx 가 죽음 프레임을 재생 (CommonConfig.Combat DeathFrameTime · DeathFadeTime). 애니 시트 `_DataExporter/preview/dot_monsters/sheets/` (줄 = 앞 · 뒤 · 옆 · 죽음) |
| 이펙트 42 | build_vfx.py | `FX/<폴더>/core · glow` + `_DataExporter/_fx_table.tsv` | Art2DBuilder 가 표로 굽는다. 스킬 아이콘(build_skillicons.py)도 같은 표 |
| 픽업 (뼈다귀 · 상자 · 고기 · 자석) | comfy_dot_ui.py(`2d_Dot_UI_Item_Icon`: SDXL base + LoRA pixel-art-xl) → build_dot_ui.py | `Sprites/pickup_*` (+ `_glow`) | PartDropper · XpGem · FieldPickup |
| 발밑 링 | build_pickups.py | `Sprites/hero_ring` | Art2DBuilder |
| 스킬 · 능력치 아이콘 43 | 위와 같은 원화 → build_dot_ui.py 가 색 칸 바탕에 얹는다 (보스 스킬 아이콘만 build_skillicons.py) | `Resources/UI/Icons/<스킬 id> · stat_*` | UISkin.SkillIcon. 틴트 흰색 |
| 스킬 트리 노드 · HUD 무기 칸 | comfy_dot_ui.py(`2d_Dot_UI_Panel_Frame` · `2d_Dot_UI_SkillTree_Backdrop`) → build_dot_ui.py | `Resources/UI/ui_node_*` · `ui_tree_backdrop` · `Icons/trait_* · node_*` | ConstellationNodeComponent · SurvivorHud. 테두리는 흰 계조, 색은 런타임 |
| UI 사각 틀 · 바 | build_uiskin.py (흰 계조 도트, 색은 런타임. 바 채움은 `ui_bar_fill`) | `Resources/UI/ui_*` | UISkin |

## 기술

| 분류 | 사용 |
|---|---|
| 엔진 | Unity 6000.3, URP 17.3 |
| 데이터 | `_DataExporter/GameData/*.js` → `node export.js` → `Assets/Resources/GameData/*.json` + 생성 클래스 |
| 검증 | `RunLoopCheck` — `Temp/runloop.request` 에 `<god|mortal>:<초>:<주인공>:<탭>:<맵>:<시드>`. 필멸은 빨리 감기(카메라 끔 · 1/30초) + `Temp/runloop_results.tsv` 한 줄 |
| 빌드 스모크 | `SlayerDog.exe -autostart -logFile <경로>` — 로비 준비 즉시 월드 진입. 진입 경로를 클릭 없이 Player.log 로 본다. 배치 빌드: `Unity.exe -batchmode -quit -projectPath . -executeMethod Jinhyeong_GameData.Editor.BuildRunner.BuildWindows` (에디터가 꺼져 있을 때) |
| 해금 | 맵: 앞 맵 클리어. 캐릭터: 시바 · 셰퍼드 · 푸들 시작, 나머지 출신 맵 클리어 (SaveData) |
