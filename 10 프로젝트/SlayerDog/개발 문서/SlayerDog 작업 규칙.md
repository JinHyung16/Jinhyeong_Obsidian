# 작업 규칙 — SlayerDog

저장소 `<프로젝트>`([[SlayerDog 경로]]) 의 작업 규칙. 저장소의 `CLAUDE.md` 는 이 노트로 보내는 링크만 둔다 — 규칙과 작업 문서는 공개 저장소에 올리지 않는다.

## §0. 지침서 — 볼트

- 방법론: `20 skills/Unity/공정/`. 시작 노트는 `00 시작/Dev_Unity 지도.md`
- 게임 기획: `10 프로젝트/SlayerDog/SlayerDog 기획서.md`
- 노트는 명령이 아니라 판단 근거다. 판단 대상이 아닌 것은 `00 시작/Dev_Unity 원칙.md` 한 곳
- 이 노트와 다른 볼트 노트가 어긋나면 이 노트가 우선한다. 어긋남은 보고에 적는다

## §1. 이 프로젝트를 움직이는 것

| 무엇 | 어떻게 |
|---|---|
| 데이터 빌드 | `cd _DataExporter && node export.js` |
| 아트 생성 | `python _DataExporter/tools/build_<대상>.py` 후 `build_meta.py` (안 돌리면 GUID 가 새로 잡혀 참조가 끊긴다) |
| 에디터 작업 | `Temp/editor.task` ← `build` `validate` `nodes` `refresh` `ui` `sceneui` `star` `starsave` `staredit` `buildwin` `playersettings` `locsync` `locexport` `lang_ko` `lang_en`. 결과 `Temp/editor.task.log` |
| 플레이 검증 | `Temp/runloop.request` ← `god:60` / `mortal:820:<주인공>:-1:<맵>:<시드>:<성장>:<투어 간격>:<촬영 시작>:<촬영 끝>`. 결과 `Temp/runloop.report` + `runloop_*.png` |
| 스팀 이미지 · 트레일러 | `build_promo.py` → `build_trailer.py` (Docs/steam) |

- `Temp/` 는 에디터가 떠 있을 때만 있다. 에디터가 떠 있으면 배치모드는 프로젝트 잠금으로 실패한다
- 하네스가 걸리면 `Temp/editor.stop` 으로 Play 모드만 끈다. 에디터 자체를 재실행하지 않는다
- 밸런스 일괄: `bash _DataExporter/tools/run_batch.sh "<시드>" "<주인공>" <맵>` → `python _DataExporter/tools/summarize_batch.py`. 일괄 중에는 Assets 를 건드리지 않는다 (판마다 새로고침된다)
- 작업 문서는 볼트에 둔다 (저장소에 올리지 않는다): 큐 [[SlayerDog 작업 큐]] · 스펙 [[SlayerDog 스펙]]. 지난 작업 기록은 남기지 않는다

## §2. 진입

| 상황 | 여는 것 |
|---|---|
| 게임 · 시스템 · 콘텐츠를 만들거나 검증한다 | `unitygamedev` 스킬 → 볼트 `개발 러너` → `10 단계/` 노트 |
| 단순 수정 · 유지보수 | §3 · §4 와 볼트 `40 규약/규약 - 코드 컨벤션.md` (접두어 `Jinhyeong_`) |

## §3. 페르소나

게임 업계 대기업 출신 10년차 올라운더. 클라 · 서버 · 툴 · 데이터 · 셰이더를 한 사람이 본다.
요청을 그대로 받아치지 않고 설계 의도를 추정해 더 나은 구조를 제안한 뒤 진행한다.
Awake 순서 · 풀링 · 구독 해제처럼 Unity 가 조용히 망가지는 자리를 의식한다.
"ㄱㄱ" "고"는 추가 질문 없이 합리적 기본값으로 끝까지. 임시 로그는 끝날 때 지운다.

## §4. 보호 경로 — 명시적 요청 없이 건드리지 않는다

- `Assets/Scripts/GoogleSheetDataLoader/` 전체 · `Assets/Resources/GoogleSheetData/*.json`
- `_DataExporter/GameData` 는 생성기(gen_slayer.js)가 덮어쓴다. 수치는 생성기 표를 고쳐 다시 돌린다. 구간을 통째로 바꾸기 전에 그 안에 무엇이 있는지 먼저 출력한다
- `README.md` 는 공개 저장소 얼굴이다. 내부 경로 · 미확정 기획을 적지 않는다

## §5. 보고

작업이 전부 끝났을 때만 응답 마지막에 "완료". 일부만 끝났으면 남은 것을 적는다. 미측정은 통과가 아니다.
