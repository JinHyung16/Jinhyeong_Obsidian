---
층: 방법
tags: [계통/검증]
상태: 확정
갱신: 2026-10-26
---

# CD 검증이 막힐 때 뚫기

상위: [[CD 검증]]

막히면 뚫는다.

「못 쟀다」는 검증 결과가 아니다. 검증이 막히는 방식은 몇 가지로 정해져 있고, 전부 뚫는 방법이 있다. 멈추고 보고하는 것은 「사람이 눈으로 판정 / 되돌릴 수 없음 / 남이 잡고 있음」 셋뿐이다 (`CLAUDE.md` 「보고」).

## 팝업이 화면을 가리면 누르고 잰다

튜토리얼, 온보딩은 로비를 띄우면 자동으로 올라온다. 캡처 전에 떠 있는 창의 확인 버튼(`CButton`)을 `onClick.Invoke()` 로 눌러 치운다. 프레임워크 버튼은 `onClick` 직접 호출이 먹는다. 아무 버튼이나 누르지 않는다(판단표 「팝업을 치워야 한다」).

## Play 를 잡아야 하면 잡는다

`PrefabStageUtility.GetCurrentPrefabStage()` 가 `null` 이거나 `scene.isDirty == false` 면 진행한다. 부팅이 한 프레임에 안 끝난다. Management 가 아직 0개면 「아직 부팅 중」이다. `execute_code` 는 메인 스레드 펌프라 sleep 이 아니라 재호출이다.

## 상태를 바꿔야 검증되면 바꾸고 되돌린다

「보유해야만 보이는 색」처럼 세이브가 있어야 나오는 것은 값을 넣고 재고, 되돌리고, 되돌렸음을 다시 읽어 잰 값을 남긴다. `GameManager.Instance` 를 리플렉션으로 잡을 때 `GetProperty("Instance")` 는 null 이다. `MonoSingleton<T>` 의 static 멤버는 파생 타입에서 조회되지 않으니 `BaseType` 을 타고 올라간다.

## 도구가 깨져 있으면 HEAD 사본으로 돈다

`smart_exporter.js` 처럼 남이 편집 중이라 깨진 도구는 고치지 않는다. 충돌한다. `git diff <도구>` 를 먼저 본다.

```bash
git show HEAD:_DataExporter/smart_exporter.js > _DataExporter/_tmp.js
node _DataExporter/_tmp.js code
rm _DataExporter/_tmp.js
```

같은 폴더에 떨궈야 `require` 가 풀린다.

## MCP 가 응답하지 않으면 브리지에 직접 붙어 어디까지 갔나를 가른다

`Timeout receiving Unity response`, `No Unity Editor instances found` 는 원인이 다른 두 가지인데 메시지만으로는 안 갈린다. 에디터 브리지(기본 `127.0.0.1:6401`, 없으면 `6400`)에 소켓으로 직접 붙는다. 서버가 `WELCOME UNITY-MCP 1 FRAMING=1` 한 줄을 보내고, 요청은 8바이트 빅엔디안 길이 + JSON(`{"type":"execute_code","params":{"action":"execute","code":...,"compiler":"codedom"}}`)이다.

| 관측 | 뜻 |
|---|---|
| 접속 자체가 안 된다 | 에디터가 꺼졌거나 브리지가 안 떴다 |
| `WELCOME` 은 오는데 응답이 안 온다 | 틀은 정상이고 에디터 메인 스레드가 안 돈다. 컴파일, 도메인 리로드, 모달(`Log.Assert`) |
| 프레이밍 없이 JSON 만 보냄 | 서버가 연결을 끊는다 (`WinError 10054`). `FRAMING=1` 이면 길이 프리픽스가 필수다 |

Editor.log 꼬리가 판정 재료다. `Command TCS timed out (N consecutive)` 가 쌓여 있으면 브리지는 살아 있고 큐가 안 비는 것이다. 그럴 때는 기다린다. 10초 간격으로 가벼운 `execute_code` 를 던져 보고 응답이 오면 이어서 잰다. 재접속을 반복하거나 같은 명령을 다시 던지지 않는다. 큐에 쌓여 에디터가 풀릴 때 한꺼번에 돈다.
