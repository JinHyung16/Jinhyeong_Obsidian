---
층: 방법
tags: [계통/검증]
상태: 확정
갱신: 2026-10-26
---

# CD Play Mode 로 화면 재기

상위: [[CD 검증]]

화면은 Play Mode 로 실측한다.

프리팹 인스펙터와 정적 스크린샷만으로 완료 처리하지 않는다.

1. 버튼이 실제로 눌리는가. `EventSystem.RaycastAll` 로 대상 중앙의 첫 결과가 자기 자신인지 본다. 라벨이 보이는 것과 히트 영역이 있는 것은 별개다.
2. LayoutGroup 아래 rect 의 폭, 높이가 모두 양수인가.
3. 부모 표시 배율이 자식에도 적용됐는가. 요소가 동시에 있는 프레임을 캡처해 본다.
4. 데이터로 갈리는 아트가 실제로 갈리는가 (배경, 초상, 적). 구역을 바꿔 보고 확인한다.
5. 지연 로드 아트가 붙었는가. 열릴 때 null 이면 계속 다시 물어야 한다.
6. 상태 전이를 실제로 클릭한다 (정지→재개, 접힘→펼침). 콜백과 상태 변화를 확인한다.
7. `[SerializeField]` 미연결 0, 꺼진 컴포넌트 0. 둘을 같은 패스에서 센다 (「프리팹 한 장을 열기 전에 세 가지를 전수로 센다」).
8. 엔티티의 스프라이트 이름을 찍어 본다. 이름이 비거나 같은 그림만 잔뜩 나오면 아트가 안 붙은 것이다.

새 인스턴스로 잴 때는 꺼진 부모 밑에 `Instantiate` 한다. `Awake` 가 안 돌아 돌아가는 게임의 매니저, 구독을 안 건드린다. `SetActive`/`enabled` 만 보는 판정은 `Awake` 없이도 그대로 잰다. 잰 뒤 `DestroyImmediate` 로 치운다.

## 프리팹 한 장을 열기 전에 세 가지를 전수로 센다

`[SerializeField]` 미연결만 세면 절반이다. 같은 패스에서 셋을 같이 센다.

| 세는 것 | 어떻게 | 놓치면 |
|---|---|---|
| 참조가 비었나 | `SerializedObject` 순회, `objectReferenceValue == null` (`m_Script`, `m_Navigation`, `m_SpriteState` 는 뺀다) | 눌러야만 드러난다 |
| 컴포넌트가 꺼졌나 | `GetComponentsInChildren<Behaviour>(true)`, `!b.enabled` | 배선이 다 맞는데 안 움직인다 |
| GameObject 가 꺼졌나 | `GetComponentsInChildren<Transform>(true)`, `!activeSelf` | 대개 의도다. 위 둘과 갈라 읽는다 |

꺼진 컴포넌트는 콘솔도 조용하고 인스펙터에서도 체크박스 하나다([[CD 꺼진 컴포넌트 함정]]). `group.SetLayoutHorizontal()` 을 직접 불러서 값이 바뀌면 그룹이 꺼졌다는 증거다.

## 프리팹 구조는 유니티에게 묻는다

`.prefab` YAML 을 직접 파싱한 계층 덤프를 근거로 쓰지 않는다. 직접 만든 파서를 유니티 덤프와 전수 대조하니 `Assets/Resources/UI` 162장 중 59장이 어긋났고 노드 30% 를 못 봤다.

| 무엇이 틀렸나 | 왜 |
|---|---|
| 중첩 프리팹 인스턴스의 속을 못 본다 | 인스턴스의 자식은 그 원본 파일에 있다. 바깥 파일에는 수정한 값만 적힌다 |
| 형제 순서가 틀린다 | 인스턴스 밑에 더한 자식은 부모의 `m_Children` 에 안 실린다. 순서를 잃으면 그리기 순서를 잃는다. BG, Frame 판정이 그 위에 서 있다 |
| 인스턴스의 rect 가 쓰레기로 나온다 | 수정 목록의 `m_SizeDelta` 를 전부 이어 붙여 엉뚱한 값이 된다 |

정본 절차. 에디터에서 `AssetDatabase.LoadAssetAtPath` 로 열고 `Transform` 을 재귀로 훑는다. Play Mode 가 아니어도 된다. 이름, `(OFF)`, 중첩 프리팹 원본, 컴포넌트(`RectTransform`, `CanvasRenderer` 제외), rect 를 찍고, `MISSING!` 컴포넌트와 `(OFF)` 도 같이 찍는다. 둘 다 스크린샷으로는 안 보인다.

rect 는 `sizeDelta` 를 그대로 찍지 않고 인스펙터와 같은 어휘로 찍는다. 점 앵커면 `Pos/Width`, 스트레치 앵커면 `Left/Right`(`Top/Bottom`) 다. `sizeDelta` 는 스트레치에서 좌우 인셋의 합이라 그걸 폭으로 읽으면 매번 틀린다 (「해상도 대응」).

## 레이아웃은 다음 호출에 잰다

창을 열거나 자식을 켜고 끈 같은 `execute_code` 안에서 `rect.width` 를 읽으면 이전 상태의 값이 나온다. 레이아웃은 프레임 끝의 `CanvasUpdateRegistry` 가 돌린다. 연다, (호출 끝), 잰다. 스크린샷도 같다(`ScreenCapture` 는 프레임 끝에 쓴다). 한 호출 안에서 before/after 를 찍어 「안 바뀐다」로 오진하기 쉽다.

## `playModeStartScene` 을 세우면 열린 씬이 디스크에 써진다

Play Mode 를 다른 씬에서 시작시키려고 `EditorSceneManager.playModeStartScene` 을 세우면 유니티가 열려 있는 씬을 먼저 저장한다. 사용자가 편집 중이던 미저장 씬이 그대로 커밋 후보가 된다.

- 재기 전에 `git status` 를 찍어 두고, 끝나고 다시 찍어 델타를 보고한다. 되돌리지 않는다. 되돌리면 사용자의 작업이 사라진다 (`CLAUDE.md` §8 `git checkout --` 금지).
- 끝나면 `playModeStartScene = null` 로 원복한다. 안 하면 사용자가 Play 를 누를 때마다 엉뚱한 씬이 뜬다.

## 자동 검증이 교착처럼 멈추면

`Log.Assert` 는 에디터에서 모달 창을 띄운다. 배치, MCP 로 돌리는 자동 검증은 그 창을 못 눌러 응답이 안 오는 것처럼 보인다. 멈춘 것이 아니라 사람을 기다리는 중이다. 자동 검증에 들어가기 전에 `EditorPrefs.SetBool("BC.DisableAssertDialog", true)` 로 끈다. 「MCP 가 응답이 없다」의 첫 용의자가 이것이고, 두 번째는 컴파일 중(`EditorApplication.isCompiling`), 세 번째가 진짜 컴파일 에러다. `dotnet build` 로 가른다.

## 화면 판정은 눈대중이 아니라 픽셀을 훑어 TSV 로 낸다

스크린샷을 보고 「맞는 것 같다」로 넘기지 않는다. 캡처한 PNG 를 다시 읽어 픽셀을 훑고 표로 떨궈서 읽는다. 유니티 안에서 끝나고 외부 이미지 라이브러리가 필요 없다.

- `ScreenCapture.CaptureScreenshot` 은 프레임 끝에 쓴다. 같은 호출에서 읽으면 옛 파일이거나 없다. 캡처한 호출과 읽는 호출을 가른다.
- `Texture2D.GetPixel` 과 `RectTransformUtility.WorldToScreenPoint` 는 둘 다 좌하단 원점이라 좌표가 그대로 맞는다. 읽기는 `ImageConversion.LoadImage`.
- 결과는 TSV 파일로 쓰고 그 파일을 읽는다. 한 줄에 「대상, 기대색, 실측색, Δ, 판정」이면 20줄이 한눈에 들어오고, 다음 회차가 같은 스크립트를 다시 돌릴 수 있다.
- 색 판정식은 헐겁게 쓰지 않는다 (실패 신호 「빨강이 2090픽셀 잡힌다」).
