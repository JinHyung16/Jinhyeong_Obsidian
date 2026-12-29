---
층: 방법
tags: [계통/빌드]
상태: 진행
갱신: 2026-10-15
---

# CD 슬랙 중계 자동 시작

상위: [[CD 슬랙에서 빌드 걸기]]

작업 스케줄러에 등록해 부팅할 때 뜬다. 계정은 사용자 계정이되 로그인하지 않아도 실행되는 방식이라, 로그아웃 상태에서도 돈다.

시작하면 슬랙 연결부터 열고 브랜치 목록은 뒤에서 읽는다. 브랜치 조회가 멈춰도 `/build` 는 받는다. 입력 창도 저장해 둔 브랜치 목록으로 바로 열고, 낡았으면 뒤에서 새로 읽는다. 슬랙은 명령을 받은 뒤 3초 안에 창을 열어야 받아 준다.

떠 있는 동안 30초마다 슬랙 연결을 확인한다. 3분 넘게 끊겨 있으면 연결을 새로 열고, 세 번 열어도 안 붙으면 스스로 끝낸다. 작업 스케줄러는 프로세스가 살아 있으면 정상으로 보므로, 연결만 죽은 상태를 프로그램이 직접 잡는다.

끝난 뒤 다시 띄우는 것은 작업 스케줄러 몫이다. 부팅 트리거 말고 5분마다 도는 트리거를 하나 더 두면, 이미 떠 있을 때는 새로 띄우지 않고(`MultipleInstances` 가 `IgnoreNew`) 꺼져 있을 때만 띄운다. 이 트리거는 관리자 권한으로만 더할 수 있다.

```powershell
$t = Get-ScheduledTask -TaskName SlackJenkinsRelay
$r = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 5)
Set-ScheduledTask -TaskName SlackJenkinsRelay -Trigger (@($t.Triggers) + $r)
```

이 방식은 비밀번호를 저장하지 않는다. 대신 계정의 자격증명 저장소를 못 여는 환경이 있는데, 그러면 브랜치 목록을 저장소에서 실시간으로 못 읽고 마지막 빌드 때의 것을 쓴다. 이 빌드 머신에서는 읽힌다.
