# 환경별 판단 찾기

같은 호숫가라도 산책로에서는 수면 반사가 귀환 지점을 가리는지가 중요하다. 배를 대는 게임에서는 옆으로 밀린 선체와 발판 사이의 틈이 더 큰 문제다. **플레이어가 여기서 무엇을 보고 어떤 행동을 결정하는가?** 그 답을 바꿀 절부터 읽는다. 아래 예시는 설계 제안이며 수용 기준은 현재 브리프의 카메라·속도·허용 오차·대상 기기에 맞춘다.

[4장 브리프](04-world-level-design.md#decision-ready-brief)에 이미 있는 의도와 제약을 사용한다. 유형이 겹쳐도 주된 실패를 설명하는 절을 먼저 고르고, 옆 환경이 그 선택을 바꿀 때만 경계나 다른 사례를 더한다. 수리할 표지판이 바닷가에 있다는 이유만으로 해양 설계를 다시 검토할 필요는 없다.

## 장소와 행동으로 고르기

| 시작할 곳 | 선택을 가르는 질문 | 함께 볼 조건 |
| --- | --- | --- |
| [호수](water-environments.ko.md#lakes) | 반사와 물가를 보는가, 접안하거나 잠수하는가? | 배는 [수면과 부력](water-environments.ko.md#contact), 수면을 넘나드는 시점은 [잠수](water-environments.ko.md#diving) |
| [강](water-environments.ko.md#rivers) | 굽이 안팎에서 건널 곳과 떠밀릴 곳을 구별할 수 있는가? | 범람과 식생이 길을 바꾸면 [습지](living-landscapes.ko.md#wetlands) |
| [바다·외해 항해](water-environments.ko.md#seas) | 높은 너울과 위협적인 짧은 파도 중 무엇을 조타로 읽는가? | [StormSea의 파장과 방향](../../analyze-unreal-development-cases/references/stormsea.ko.md#scale) |
| [해안·암초](water-environments.ko.md#coasts) | 파도가 부딪힐 곳과 상륙할 곳을 미리 알 수 있는가? | [WaterLab의 통로 시험](../../analyze-unreal-development-cases/references/stormsea.ko.md#shore) |
| [서핑](water-environments.ko.md#surfing) | 어느 쪽으로 무너질 파도를 언제 타고 빠져나가는가? | [선박 사례를 옮길 수 없는 지점](../../analyze-unreal-development-cases/references/stormsea.ko.md#transfer) |
| [폭포](water-environments.ko.md#waterfalls) | 낙차가 먼 표지인가, 물막 뒤를 통과하는가? | 들어간 뒤 공간이 달라지면 [지상과 지하 연결](terrain-transitions.ko.md#portals) |
| [산악](terrain-relief.ko.md#mountains) | 고개를 향해 오르는 동안 능선이 다음 선택을 언제 드러내는가? | 벽을 직접 오르면 [절벽](terrain-relief.ko.md#cliffs) |
| [절벽](terrain-relief.ko.md#cliffs) | 발판과 배경 암벽 중 무엇이 몸과 카메라를 받쳐야 하는가? | 아래 길과 겹치면 [지하 세계](terrain-transitions.ko.md#underground) |
| [협곡](terrain-relief.ko.md#canyons) | 협착부가 진행 방향을 잡아 주는가, 퇴로를 가리는가? | 물길이 이동을 좌우하면 [강](water-environments.ko.md#rivers) |
| [사막](terrain-relief.ko.md#deserts) | 노출된 횡단에서 무엇으로 방위와 거리를 판단하는가? | 바람이 능선을 만들면 [사구](terrain-relief.ko.md#dunes) |
| [사구](terrain-relief.ko.md#dunes) | 마루 너머의 경사를 언제 예측하고 감속해야 하는가? | 모래가 암반으로 넘어가면 [경계](terrain-transitions.ko.md#boundaries) |
| [숲](living-landscapes.ko.md#forests) | 햇빛 드는 틈과 실제 지나갈 길이 어떻게 다른가? | 밝은 공터의 원경까지 바뀌면 [초지](living-landscapes.ko.md#grasslands) |
| [초지](living-landscapes.ko.md#grasslands) | 먼 윤곽만 필요한가, 풀에 몸을 숨기는가? | [초지 제작 기록](../../analyze-unreal-development-cases/references/meadow-reuse-review.ko.md) |
| [습지](living-landscapes.ko.md#wetlands) | 젖어 보이는 땅과 지금 발을 디딜 수 있는 땅이 같은가? | 수위에 따라 이동 방식이 달라지면 [경계](terrain-transitions.ko.md#boundaries) |
| [동굴](terrain-transitions.ko.md#caves) | 좁아지는 단면에서 몸과 시점이 함께 통과하는가? | [실내 이동 시험](04-world-level-design.md#9-collision-polish-and-release-validation) |
| [지하 세계](terrain-transitions.ko.md#underground) | 겹친 층과 되돌아갈 길을 어디서 구분하는가? | 지표 복귀가 문제면 [출입구](terrain-transitions.ko.md#portals) |
| [지상과 지하 연결](terrain-transitions.ko.md#portals) | 밝기와 소리가 바뀔 때 반대편 길과 충돌이 준비되는가? | [월드 스트리밍](04-world-level-design.md#world-scale-streaming-contract) |
| [환경·지형의 경계와 전환](terrain-transitions.ko.md#boundaries) | 눈에 보이는 변화, 물성, 이동 규칙은 같은 선에서 바뀌어야 하는가? | 양쪽을 따로 시험해도 접합부에서만 실패하면 이 절부터 읽는다. |

## 구현 대상에서 거꾸로 찾기

- **지형과 메시**가 갈리면 단면 하나에 지지면, 돌출부와 통행 공간을 겹쳐 본다. [절벽](terrain-relief.ko.md#cliffs)과 [동굴](terrain-transitions.ko.md#caves)의 국소 선택이 넓은 지형 변경으로 이어질 때 [기존 지형 표현 검토](04-world-level-design.md#terrain-representation-review-before-broad-terrain-mutation)를 따른다.
- **물리와 조작**이 화면과 어긋나면 [수면·부력·접촉](water-environments.ko.md#contact)이나 [경계 판정](terrain-transitions.ko.md#boundaries)에서 같은 위치와 시각을 대조한다. **거품·물보라·후류·충돌음**이라면 [무엇이 언제 어디에 남아야 하는지](../../analyze-unreal-development-cases/references/stormsea.ko.md#effects)부터 구별한다.
- **재질과 PCG**가 서로 다른 지형을 묘사하면 [초지](living-landscapes.ko.md#grasslands)처럼 원본 분포를 대조한다. **조명과 카메라**는 [고정 조건과 이동 시야](../../analyze-unreal-development-cases/references/stormsea.ko.md#view)를 나눠 보고, 어두운 부두의 길 찾기가 목적일 때만 [조명과 소리의 통합](04-world-level-design.md#8-layered-lighting-and-audio-integration)을 더한다.
- **비용이나 끊김**이 문제면 [첫 진입과 왕복](terrain-transitions.ko.md#portals), [반복되는 효과의 비용](../../analyze-unreal-development-cases/references/stormsea.ko.md#cost)을 구분한다. 한쪽을 안정화한 뒤 다른 쪽을 바꿔야 어떤 비용을 줄일지 판단할 수 있다.

대표 구간은 기존 탐색이나 [제작 단계](04-world-level-design.md#concept-to-production-workflow)에서 가설을 가장 싸게 기각할 장소다. 새 승인 단계는 없다. 조작이 원인이면 시각 작업을 늘리기 전에 동작부터 재현하고, 비교가 깨지면 마지막으로 비교 가능한 상태로 돌아간다. 구간에서 통과한 항목과 넓은 범위에서 아직 확인할 항목은 구분한다.

<a id="reuse"></a>
## 다음 제작에 남길 판단

[16장의 사례 구조](../../analyze-unreal-development-cases/references/16-case-studies.md#learning-from-a-level)를 그대로 쓴다. 기존 브리프와 검증 기록을 연결하면 된다. 별도 양식이나 종료 승인은 필요 없다.

| 기존 기록에서 찾을 것 | 다음 작업자가 읽을 내용의 예 |
| --- | --- |
| 최초 의도와 성공 기준 | 큰 너울을 유지하면서 다음 마루를 읽고 조타하기. 대화에서 복원한 기준이며 목표 간격은 미지정이었다. |
| 실패, 대안과 선택 이유 | 높이를 키운 뒤 산봉우리처럼 보였다. 높이를 되돌리면 위협까지 줄어들어, 짧은 파형이 경사에 미치는 영향을 먼저 살폈다. |
| 구현·수정과 검증 | 성분별 진폭을 두고 파장과 주기를 바꿨다. [같은 선별 기준으로 측정한 간격](../../analyze-unreal-development-cases/references/stormsea.ko.md#scale)은 늘었다. 조타 성공률은 미측정이다. |
| 재사용할 판단과 한계 | 높이와 마루를 만나는 간격을 분리한다. 항로와 이동 속도가 달라지면 간격을 다시 잰다. [바다](water-environments.ko.md#seas)와 [서핑](water-environments.ko.md#surfing)에서 각각 해 볼 시험을 연결한다. |

관찰을 설명할 원인이 여럿이면 가설로 남긴다. 증거가 부족해도 실패와 미실행 수정안을 조사 메모로 구별해 둘 수 있다. 새 결과가 나오면 이전 조건을 보존하고 달라진 판단과 양방향 링크만 고친다.

## 다음 장소와 사례를 더할 때

새로운 이름이 기존 선택을 바꾸지 않으면 해당 절에 반례를 보탠다. **선택이나 실패 원인이 달라질 때** 가까운 묶음에 고유한 영문 앵커와 절을 두고 위 표에서 찾을 수 있게 한다. 형성 근거가 공간과 행동에 주는 제약을 설명하고, 두 대안의 비용과 반례, 실패를 가를 구간과 관측 기준을 적는다. 새 묶음이라면 4장과 소유 스킬에서도 연결한다. 실제 제작 기록은 [16장 환류 방법](../../analyze-unreal-development-cases/references/16-case-studies.md#learning-from-a-level)으로 연결하고, 선례가 없으면 구성한 시험이라고 밝힌다. 새 경로와 조건을 바꾼 요청 한 쌍으로 선택이 달라지는 이유를 확인한다.
