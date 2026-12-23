# 환경 설계 지침과 제작 사례 연결 검토

2026년 12월 23일 · Unreal Development Handbook for Codex 개발 작업본 검토

## 무엇을 바꿨나

[4장의 환경별 판단 찾기](../../skills/design-unreal-worlds-and-levels/references/environment-design.ko.md)에서 **장소와 플레이 행동** 또는 **구현 대상**으로 필요한 절을 고른다. 브리프에 적어 둔 의도와 제약을 유지하면서, 이번 선택을 바꿀 자연 조건·제작 사례·반례를 찾아 기존 대표 구간에서 시험하는 구조다. [제작 결과를 다음 선택에 반영하는 예](../../skills/design-unreal-worlds-and-levels/references/environment-design.ko.md#reuse)는 16장의 기존 사례 구조에 맞췄다. 필수 보고서나 승인 단계는 추가하지 않았다.

가령 [NOAA의 풍파 설명](https://oceanservice.noaa.gov/education/tutorial_currents/03coastal1.html)은 바람이 수면 위를 지나온 거리를 고려할 근거가 된다. 좁은 만에 외해의 수치를 적용할 근거는 제공하지 않는다. [StormSea의 너울 기록](../../skills/analyze-unreal-development-cases/references/stormsea.ko.md#scale)은 당시 선체와 이동 조건에서 파고와 조타 간격을 따로 다룬 이유를 보여 준다. 이런 방식으로 자연 원리, 제작 관찰, 다음 실험을 분리했다.

## 독립 세션이 선택한 지침

작성에 참여하지 않은 읽기 전용 세션이 새 작업본의 README와 SKILL.md에서 시작했다. 예상 답은 전달하지 않았다. 아래는 응답에서 추린 선택과 제안이다. 각 행의 플레이 시험은 실행하지 않았다.

| 구성한 요청 | 선택한 지침 | 선택을 검증할 최소 비교 |
| --- | --- | --- |
| 호숫가 산책 중 돌아갈 계단이 반사에 가린다. 입수할 수 없다. | [호수](../../skills/design-unreal-worlds-and-levels/references/water-environments.ko.md#lakes)와 FrostLake 반사 기록 | 같은 귀환 시점에서 반사와 노출을 하나씩 바꾼다. 갈림길 전에 계단이 읽히는지 본다. |
| 같은 장소에서 나룻배의 승선이 수위에 따라 어긋난다. | [수면과 부력](../../skills/design-unreal-worlds-and-levels/references/water-environments.ko.md#contact)과 [높이 조회의 한계](../../skills/analyze-unreal-development-cases/references/stormsea.ko.md#contact) | 바람을 끄고 허용 수위 양끝에서 흘수선·발판·승선 판정을 같은 시각에 대조한다. |
| 화물선이 사선으로 풍랑을 만나 급선회하면 지난 거품도 함께 돈다. | [바다](../../skills/design-unreal-worlds-and-levels/references/water-environments.ko.md#seas)와 [선미 이력](../../skills/analyze-unreal-development-cases/references/stormsea.ko.md#effects) | 사선 입사와 선회 한 번으로 먼저 잠기는 쪽과 지나간 항적의 위치를 본다. 격자 교대 횟수로 연속성을 판단하지 않는다. |
| 바위를 옮긴 뒤 그 사이를 지나 파면을 타는 보드 코스를 만든다. | [WaterLab의 암초](../../skills/analyze-unreal-development-cases/references/stormsea.ko.md#shore)와 [서핑](../../skills/design-unreal-worlds-and-levels/references/water-environments.ko.md#surfing) | 한 바위만 옮겨 옛 차폐 자료를 찾는다. 별도로 한 마루에서 출발 시점을 바꿔 성공과 늦은 실패가 갈리는지 본다. |
| 사구를 넘은 차량이 협곡의 동굴로 들어갔다 후진한다. 첫 진입에서만 바닥이 늦게 보인다. | [사구](../../skills/design-unreal-worlds-and-levels/references/terrain-relief.ko.md#dunes)와 [지상·지하 연결](../../skills/design-unreal-worlds-and-levels/references/terrain-transitions.ko.md#portals) | 첫 진입과 즉시 복귀, 재진입, 노출 고정을 비교한다. 최초 표시와 착지면 준비의 시한을 분리한다. |
| 물때마다 갈대가 움직인다. 낮은 품질에서도 AI가 같은 길로 추격해야 한다. | [습지](../../skills/design-unreal-worlds-and-levels/references/living-landscapes.ko.md#wetlands)와 [PCG 공간 정보](../../skills/design-unreal-automation-and-pcg/references/09-procedural-systems-pcg.md#couple-substrate-and-vegetation-through-shared-spatial-data) | 같은 둑에서 두 수위와 다시 불러온 상태를 대조한다. 장기 군락, 현재 수심과 통행 경로를 구분한다. |
| 실내 장식 이름만 바꾼다. | 환경 지침을 생략하고 [작업 범위](../../skills/design-unreal-worlds-and-levels/references/04-world-level-design.md#when-to-use)를 구분했다. | 대상이 Actor 표시 이름인지 에셋 이름인지에 따라 변경 범위와 참조 확인이 다르다. 이 판단은 편집 허가나 특정 작업 모드 진입을 뜻하지 않는다. |

첫 두 요청은 행동이 바뀌면서 필요한 증거가 달라졌고 마지막 요청은 환경 지식이 불필요했다. 이 시연은 경로 선택 가능성을 확인한 것이다. 개편 전후를 통제한 학습 효과 비교나 설치된 플러그인의 자동 선택률 측정은 수행하지 않았다.

## 검증과 남은 범위

- 기존 59개에 탐색·연결·근거 범위 검사 5개를 추가해 64개가 통과했다. 두 설계 계약의 예시 검증과 9개 스킬의 형식 검사도 통과했다.
- 개발 작업본의 내부 링크와 절 위치를 확인했다. 공개판에서 제공하지 않는 보조 자료는 4장과 초지 사례로 연결했다. 새 지침에 연결된 공개 자료는 중복을 제외해 25개다. 자동 검사는 외부 사이트의 가용성을 보증하지 않는다.
- 별도의 읽기 전용 내용 검토에서 잠수 경로와 증거 버전 구분을 보완하라는 의견이 나왔다. [Larkwater의 수영·시점 전환](../../skills/design-unreal-worlds-and-levels/references/water-environments.ko.md#diving)과 [주요 원자료 16개의 식별값](../../skills/analyze-unreal-development-cases/references/stormsea.ko.md#records)을 보강하고 재검토했다.
- UE5_9의 보존 자료를 대조했다. 현 빌드의 선체 접촉, 이동하는 암초와 서핑, 충격음 청감·카메라 체감, 목표 기기 패키지 성능과 장시간 안정성은 새 검증이 필요하다.
- 설계 지침 검토에는 UE5_9와 Editor Skills의 수정이 필요하지 않았다. 릴리스 시점의 검사 범위는 [발행 기록](../releases/v0.2.21.md)에 별도로 남긴다.

## 이번에 변경한 파일

작업을 시작할 때 로컬에 있던 변경을 기준으로 구분했다. 신규 8개와 기존 13개다.

| 구분 | 파일 |
| --- | --- |
| 신규 환경 지침 5개 | [environment-design.ko.md](../../skills/design-unreal-worlds-and-levels/references/environment-design.ko.md) · [water-environments.ko.md](../../skills/design-unreal-worlds-and-levels/references/water-environments.ko.md) · [terrain-relief.ko.md](../../skills/design-unreal-worlds-and-levels/references/terrain-relief.ko.md) · [living-landscapes.ko.md](../../skills/design-unreal-worlds-and-levels/references/living-landscapes.ko.md) · [terrain-transitions.ko.md](../../skills/design-unreal-worlds-and-levels/references/terrain-transitions.ko.md) |
| 신규 사례·테스트·기록 3개 | [stormsea.ko.md](../../skills/analyze-unreal-development-cases/references/stormsea.ko.md) · [test_environment_design.py](../../tests/test_environment_design.py) · 이 검토 기록 `docs/reviews/environment-design.ko.md` |
| 목차와 스킬 5개 | [README.md](../../README.md) · [reason-about-unreal-development](../../skills/reason-about-unreal-development/SKILL.md) · [design-unreal-worlds-and-levels](../../skills/design-unreal-worlds-and-levels/SKILL.md) · [analyze-unreal-development-cases](../../skills/analyze-unreal-development-cases/SKILL.md) · [validate-unreal-production](../../skills/validate-unreal-production/SKILL.md) |
| 기존 장 6개 | [04](../../skills/design-unreal-worlds-and-levels/references/04-world-level-design.md) · [09](../../skills/design-unreal-automation-and-pcg/references/09-procedural-systems-pcg.md) · [10](../../skills/validate-unreal-production/references/10-rendering.md) · [11](../../skills/validate-unreal-production/references/11-performance-scalability.md) · [12](../../skills/validate-unreal-production/references/12-validation-testing-debugging.md) · [16](../../skills/analyze-unreal-development-cases/references/16-case-studies.md) |
| 판단 평가 연습 2개 | [judgment-evaluation.md](../../skills/validate-unreal-production/references/judgment-evaluation.md) · [judgment-evaluation.ko.md](../../skills/validate-unreal-production/references/judgment-evaluation.ko.md) |
