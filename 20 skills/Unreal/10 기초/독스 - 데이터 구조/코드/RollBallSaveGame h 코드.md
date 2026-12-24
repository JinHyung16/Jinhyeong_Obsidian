---
분류: 기초
성격: 독스
tags:
  - devunreal
  - 기초
---

# RollBallSaveGame h 코드

상위: [독스 - 데이터 구조](독스%20-%20데이터%20구조.md)

`Source/RollBall/Skill/RollBallSaveGame.h`

<!-- code: Source/RollBall/Skill/RollBallSaveGame.h -->
<details>
<summary>RollBallSaveGame.h (27줄)</summary>

```cpp
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/SaveGame.h"
#include "RollBallSaveGame.generated.h"

UCLASS()
class ROLLBALL_API URollBallSaveGame : public USaveGame
{
	GENERATED_BODY()

public:
	UPROPERTY(BlueprintReadWrite, Category = "RollBall|Save")
	TMap<int32, int32> SkillLevelsByPlacementId;

	UPROPERTY(BlueprintReadWrite, Category = "RollBall|Save")
	int32 Gold = 0;

	UPROPERTY(BlueprintReadWrite, Category = "RollBall|Save")
	int32 BestStage = 0;

	UPROPERTY(BlueprintReadWrite, Category = "RollBall|Save")
	int32 CurrentRunBestStage = 0;

	UPROPERTY(BlueprintReadWrite, Category = "RollBall|Save")
	int32 RebirthCount = 0;
};
```

</details>
<!-- /code -->
