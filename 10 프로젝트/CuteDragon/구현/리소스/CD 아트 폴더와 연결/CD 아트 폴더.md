---
층: 방법
tags: [계통/아트, 계통/프리팹]
상태: 확정
갱신: 2026-11-03
---

# CD 아트 폴더

상위: [[CD 아트 폴더와 연결]]

| 폴더 | 내용 |
|---|---|
| `_Art/UI/` | UI 그림. `Icons`(`ui_icon_*` 128×128 흰 단색), `Currency`(재화 색 그림), `Common`(공통 판과 틀 [[UI 공통 판과 틀 그림]]), `Element`, `Stat`, `SkillIcons`, `UltimateIcons`, `AttackIcons`, `AugmentIcons`, `ExclusiveWeaponIcons`, `Lobby`(본부 건물과 부지 `ui_hq_*` 포함), `Headquarters`(본부 맵), `Loading`, `Pattern`, `Animations`. 판타지 배경, 본부, 로비 아이콘은 ComfyUI `D:/ComfyUI/scripts/dg_world.py`, `dg_plot.py` 로 뽑는다 |
| `_Art/Characters/<엘피스>/`, `Spirit/` | 엘피스 파츠와 일러스트, 정령 |
| `_Art/Enemy/<등급>_<이름>/` | 적 파츠와 일러스트. 등급은 `Normal`, `Elite`, `Boss`, `Supply`. `Zone/` 은 지역별 적, `Terrain/` 은 지형 조각 |
| `_Art/Stage/<테마>/` | 스테이지 배경 |
| `_Art/Projectile/` | 탄. `Character`, `Enemy`, `Spirit`, `Skill`, `Glow` |
| `_Art/Fx/`, `_Art/Cinematic/` | 연출 그림, 시작 연출 |
| `_Art/_Atlas/` | 스프라이트 아틀라스 |
| `Assets/Sound/` | 소리 [[CD 사운드]] |

어느 폴더가 어느 아틀라스에 드는지는 `_Art/_Atlas/*.spriteatlasv2` 의 packables 가 정한다. 폴더 자체가 아틀라스에 물리므로 프레임 뭉치를 아무 데나 두지 않는다 [[CD 아틀라스와 빌드]].
