# SlayerDog 콘텐츠 연결

상위: [[SlayerDog 스펙]]

| 무엇 | 생성기 | 출력 | 묶는 곳 |
|---|---|---|---|
| 캐릭터 10 | comfy_dot_heroes.py(ComfyUI 워크플로우 `2d_Dot_SD_DogHero_3View` 원화) → build_dot_heroes.py, 걷기 2프레임 | `Sprites/dog_<키>_*`, `Resources/Lobby/portrait_<키>` | Art2DBuilder.HeroKeys = RunSelection.Heroes 순서 = Part.owner |
| 고유 공격, 무기, 맵 표 | gen_slayer.js → export.js | `GameData/Skill/*`, `Tables/map` | SkillRegistry, MapRegistry |
| 맵 바닥, 소품 10 | comfy_dot_ui.py (`prop_*`, `ground_*`, 바닥은 LoRA 끔) → build_stage.py (채택 원화는 PICK) | `Stage/<맵키>/tile_stage_1~4 · deco_*` | Art2DBuilder → `obj_ground_<맵키>` = Map.groundKey |
| 맵 보스 10 | comfy_dot_monsters.py(ComfyUI 워크플로우 `2d_Dot_SD_Monster_3View` 원화) → build_dot_monsters.py | `Sprites/mob_<맵키>_boss_*` | 적 타입 boss 하나 + 맵 스킨. 패턴 = Tables/map bossSkills (gen_slayer.js BOSS_SKILLS) → Enemy.MarkAsBoss 가 장착 |
| 맵 적 스킨 50 | comfy_dot_monsters.py(ComfyUI 워크플로우 `2d_Dot_SD_Monster_3View` 원화) → build_dot_monsters.py (앞, 뒤, 옆 걷기 2프레임 + 죽음 2프레임) | `Sprites/mob_<맵키>_<역할>_*` | SpriteSetLibrary 키 `<맵키>:<역할>`, Enemy.ApplyType 이 지금 맵 먼저. 죽으면 DeathFx 가 죽음 프레임을 재생 (CommonConfig.Combat DeathFrameTime, DeathFadeTime). 애니 시트 `_DataExporter/preview/dot_monsters/sheets/` (줄 = 앞, 뒤, 옆, 죽음) |
| 이펙트 42 | build_vfx.py | `FX/<폴더>/core · glow` + `_DataExporter/_fx_table.tsv` | Art2DBuilder 가 표로 굽는다. 스킬 아이콘(build_skillicons.py)도 같은 표 |
| 픽업 (뼈다귀, 상자, 고기, 자석) | comfy_dot_ui.py(`2d_Dot_UI_Item_Icon`: SDXL base + LoRA pixel-art-xl) → build_dot_ui.py | `Sprites/pickup_*` (+ `_glow`) | PartDropper, XpGem, FieldPickup |
| 발밑 링 | build_pickups.py | `Sprites/hero_ring` | Art2DBuilder |
| 스킬, 능력치 아이콘 43 | 위와 같은 원화 → build_dot_ui.py 가 색 칸 바탕에 얹는다 (보스 스킬 아이콘만 build_skillicons.py) | `Resources/UI/Icons/<스킬 id> · stat_*` | UISkin.SkillIcon. 틴트 흰색 |
| 스킬 트리 노드, HUD 무기 칸 | comfy_dot_ui.py(`2d_Dot_UI_Panel_Frame`, `2d_Dot_UI_SkillTree_Backdrop`) → build_dot_ui.py | `Resources/UI/ui_node_*`, `ui_tree_backdrop`, `Icons/trait_* · node_*` | ConstellationNodeComponent, SurvivorHud. 테두리는 흰 계조, 색은 런타임 |
| UI 사각 틀, 바 | build_uiskin.py (흰 계조 도트, 색은 런타임. 바 채움은 `ui_bar_fill`) | `Resources/UI/ui_*` | UISkin |
