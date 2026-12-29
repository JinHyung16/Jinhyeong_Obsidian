---
층: 방법
tags: [계통/액션스크립트]
상태: 확정
갱신: 2026-10-02
---

# CD 태그 스크립트 대전제

상위: [[CD 태그 액션 스크립트 설계]]

클라가 기획이 쓴 원문을 그대로 읽는다.

```
기획   _DataExporter/ActionScript/Design/Weapon/**/*.js   기획이 쓴다
   ↓   액션스크립트_내보내기.bat                       Assets/GameData/ActionScripts/Weapon/**/*.txt 사본으로 맞춘다
C#     ActionScriptReader                               어드레서블 라벨 action_script 로 사본을 읽는다
       ActionParser → ActionEmitter → 검사기            파싱, 검사, 단위환산, Id 해석을 여기서 한다
       TagCategory/** 클래스가 어휘다                    진실 소스
   ↓
       WeaponMethodScript
```

- 러너는 무기 하나다. 스테이지 등장과 적 움직임은 스크립트를 쓰지 않는다. [[CD 액션 스크립트]] 「판단이 필요한 자리」
- 참조 구현 dfw 가 이 모양이다. `SimpleActionScriptContainer.ReadXml` 에서 `XmlDocument` + `XMLActionReader.LoadDoc(doc, path)` 로 런타임에 읽고, 신원은 캐릭터 표의 스크립트 컬럼이 준다. dfw 엔 인터프리터가 없다. XML 은 언어가 아니라 「어떤 C# 클래스를 어떤 값으로 쓸지」 적은 트리고, `Condition="CollideWall"` 은 코드가 아니라 이름이다. 우리도 같다.

## 용어

한 개념 = 한 단어

| 개념 | 말 | 코드 |
|---|---|---|
| 누가 이 스크립트를 도나 | 러너 | `Design/<러너>/` 폴더, 파서 인자 `runner`, `Weapon` |
| 어휘 묶음 (원장 파일, 문서 절) | 계통 | `TagDefinition.Category`, 폴더(네임스페이스)에서 뽑는다. 아무것도 게이트하지 않는다 |
| 블록이 열어 놓은 이름 | 자리 | 블록 태그의 `Name` 그대로 + `root` |
| 그 태그가 올 수 있는 자리 목록 | 올 자리 | `In`, 여기만 게이트다 |
| 값 태그가 붙는 대상 | 수식 대상 | 받는 쪽의 `Modifiers` |

러너와 계통은 다른 축이다. 무기 러너 하나가 `common`, `move`, `weapon` 계통을 다 쓴다.

---
