---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# 언리얼 UI 구조 사용법

상위: [독스 - 언리얼 UI 구조](독스%20-%20언리얼%20UI%20구조.md)

## C++ 위젯을 블루프린트로 만들기

1. 콘텐츠 브라우저에서 위젯 블루프린트를 새로 만든다
2. 부모 클래스를 묻는 창에서 만든 C++ 클래스를 고른다
3. 직접 그리는 위젯이면 캔버스에 아무것도 안 올려도 된다

이미 만든 위젯의 부모를 바꾸려면 그래프 탭의 Class Settings 에서 Parent Class 를 고른다.

## 화면에 올리기

```cpp
UUserWidget* Widget = CreateWidget(GetWorld(), WidgetClass);
Widget->AddToViewport();
```

마우스를 쓰는 화면이면 입력 모드를 같이 바꾼다. 안 하면 클릭이 게임으로 샌다.

```cpp
PlayerController->SetShowMouseCursor(true);
UWidgetBlueprintLibrary::SetInputMode_UIOnlyEx(PlayerController, Widget);
```
