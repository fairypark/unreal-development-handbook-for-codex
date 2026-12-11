# UE 5.9 정식판 도입 검토

2026년 12월 12일 기준 · [13장 영문 원문](13-production-pipeline.md#ue-59-release) · [Epic의 12월 10일 발표](https://www.unrealengine.com/news/unreal-engine-5-9-is-now-available) · [정식 릴리즈 노트와 업그레이드 항목](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes) · [프리뷰 시험 기록](ue-5-9-preview.ko.md)

**에디터를 5.9로 옮기면 웹 배포 일정도 확정할 수 있을까?** 이번에 확인한 Windows 설치본에서는 복제한 Blueprint의 함수가 저장 후에도 남았다. 같은 설치본에 웹 타깃용 에디터 모듈은 있었지만 Shipping에 필요한 파일 하나가 없었다. 에디터 작업을 시험할 근거는 확보했다. 웹 배포를 약속하려면 실제 빌드 환경과 플레이어 기기에서 확인할 일이 남았다.

## 같은 5.9.0에서 다시 확인한 것

| 근거 | 관찰 | 이 결과로 판단할 수 있는 범위 |
| --- | --- | --- |
| **정식판 CL 61469031**에서 직접 실행 | 빈 시험 프로젝트에서 프리뷰와 동일한 Python 스크립트를 사용했다. 첫 프로세스가 Actor Blueprint를 만들고 저장한 뒤 복제본에만 빈 함수를 추가하고 컴파일·저장했다. 새 프로세스에서 두 에셋을 열자 복제본에만 함수가 있었고 다시 컴파일됐다. 두 실행 모두 오류 0건, 경고 0건이었다. | 직접 Python으로 편집한 함수 그래프의 저장 범위를 확인했다. 함수 실행과 루트 컴포넌트 교체는 시험하지 않았다. |
| **프리뷰 CL 60351404**의 기존 기록 | 같은 빈 프로젝트 시험 외에 UE5_9 프로젝트에서 MCP로 GameMode 복제본을 편집한 기록이 있다. | 정식판에서 MCP를 쓸 팀은 해당 프로젝트와 도구로 한 건을 다시 확인한다. [프리뷰의 루트 교체 및 도구 누락 보고](https://forums.unrealengine.com/t/unreal-engine-5-9-megajam-preview/2852840/3)만으로 정식판의 재현 또는 수정 여부를 판단할 수 없다. |
| 정식판 설치 구성 확인 | Wasm 타깃용 에디터 모듈이 있었다. `BaseEngine.ini`가 Shipping에 요구한 `Engine/Binaries/Wasm/UnrealGame-Wasm-Shipping.target`은 없었다. | 이 PC에서는 설치 구성 확인까지만 진행했다. 다른 설치본의 지원 여부는 열려 있다. 정식판 패키징이나 브라우저 실행 결과는 없다. |

[6장 Blueprint](../../design-unreal-blueprint-and-cpp/references/06-blueprint.md#scripted-graph-edits-in-ue-59) · [8장 자동화](../../design-unreal-automation-and-pcg/references/08-automation-python.md#python-as-an-option)

## 웹 배포를 결정하는 순서

Epic은 Web을 Experimental로 분류한다. [출시 발표](https://www.unrealengine.com/news/unreal-engine-5-9-is-now-available)는 소스 빌드와 C++ 프로젝트를 요구한다. [Windows 패키징 가이드](https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project-for-webassembly?lang=en-US)는 설치형 엔진도 열거하고 C++을 요구한다. [릴리즈 노트](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes)도 개요는 코드 프로젝트로 한정하지만 세부 요건에는 콘텐츠 전용 프로젝트까지 언급한다. 소스 빌드 유지 비용을 확정하거나 Launcher 지원을 약속하기 전에 실제 빌드 머신에서 Wasm 지원 구성과 C++ 시험 프로젝트로 확인한다. Blueprint 전용 팀은 네이티브 빌드를 유지할 비용도 따져야 한다.

1. **작은 맵으로 배포 경로를 확인한다.** 지원 구성이 갖춰지면 대표 맵을 Shipping으로 패키징하고 예정한 주소에서 연다. 웹은 모바일 렌더링 경로를 사용한다. 데스크톱 화면이 Nanite, 가상 섀도 맵 또는 하드웨어 레이 트레이싱에 의존한다면 대체 표현을 먼저 확인한다.
2. **메뉴와 조작을 확인한다.** [Epic이 보고한 UE-419831](https://forums.unrealengine.com/t/unreal-engine-5-9-released/2880274)에서는 iOS 26.0.1의 iPhone에서 장면과 입력이 살아 있어도 메뉴와 가상 조이스틱이 보이지 않았다. 지원할 OS와 브라우저에서 메뉴를 읽고 동작 하나를 완료해 본다. 지원에서 제외하는 기기에는 호환성 안내가 실제로 뜨는지 확인한다.
3. **저장한 진행을 확인한다.** 체크포인트에 도착해 일회성 보상을 받고 저장한다. 같은 브라우저 프로필과 출처에서 새로고침한다. 위치가 복원되고 보상을 다시 청구해도 지급량은 0이어야 한다. 먼저 정식판 기본 페이지 인자로 시험한다. 초기화가 재현될 때만 [프리뷰 UE-412003의 우회 방법](ue-5-9-preview.ko.md)을 비교한다. 복구할 수 있도록 이전 빌드와 원본 슬롯을 남긴다.

## 프로젝트에 해당하는 변경만 고르기

아래는 도입 전에 사용할 비교 사례다. 별도로 표시한 소스·설정 확인 외에 정식판 게임을 실행해 얻은 결과는 없다.

### 자동화와 콘텐츠

- **재연결 후 편집** — 5.9의 확장 Python 스크립팅과 Unreal MCP 도구는 Experimental이다. 에디터 재시작 후에도 연결이 이어질 수 있으므로 프로젝트, 대상, 허용 작업과 제공 도구를 다시 확인한다. 진행 상황을 요청하고 서버 전송 이벤트(SSE)를 받는 클라이언트는 `tools/call`의 진행 메시지와 최종 결과를 구분해야 한다. 응답이 끊겼다면 복제본의 함수와 저장 상태부터 확인해 중복 생성을 막는다.
- **Fab과 Canvas** — [Fab 도구](../../design-unreal-content-architecture/references/05-content-asset-architecture.md#keep-discovery-acquisition-and-approval-distinct)로 지붕 후보를 비교할 때는 상세 정보까지만 본다. 무료 다운로드에도 약관 동의가 따를 수 있다. 획득 권한과 대상을 확인한 뒤 별도 공간에서 폭과 재질 비용을 시험한다. [외부 에이전트와 Canvas](../../guide-unreal-ai-development/references/15-ai-assisted-development.md#evidence-and-independent-evaluation)를 쓸 때는 제공자에게 이미지를 보낼 권한과 비용, 검토자가 받은 원본을 확인한다. 나무 사이 빈틈은 실제 게임 카메라로 판단한다. 프리뷰에서도 같은 카메라의 AI 가공본은 확보하지 못했다.

### 게임플레이와 코드

- **[StateTree와 입력](../../design-unreal-gameplay-architecture/references/03-gameplay-architecture.md#state-and-input-in-ue-59)** — 루트 전환 후에도 전역 태스크와 평가기의 데이터가 남는다. 배달원이 복귀할 때 신원은 유지하되 이전 목적지는 지워지는지 본다. 강제 전환은 진입 조건을 건너뛰므로 목적지가 닫힌 상태에서도 시험한다. 완료가 지연되면 어떤 태스크가 상태 완료에 기여하는지 확인한다. Common UI와 Enhanced Input의 연동 변경은 Beta다. 중첩 창을 닫을 때 포커스가 한 단계씩 돌아오고 같은 버튼이 월드 상호작용까지 실행하지 않는지 본다. 이동을 허용한 오버레이에서는 이동이 유지돼야 한다.
- **[Gameplay Ability System](../../design-unreal-blueprint-and-cpp/references/07-cpp.md#prediction-identity-in-ue-59)** — 정식판 `GameplayEffect.h`와 구현에서 기존 키 단독 조회의 사용 중단 표시와 새 클래스 비교를 확인했다. 속도 효과와 기력 효과가 같은 예측 키를 써도 속도 효과만 도착했을 때 기력 효과까지 승인하면 안 된다. `HasReceivedEffectOfClassWithPredictedKey`에 기대한 클래스를 전달하고 두 도착 순서를 모두 시험한다. 같은 클래스의 개별 효과까지 구별해야 한다면 식별 기준이 더 필요하다.

### 월드와 렌더링

- **지형과 식생** — [Mesh Terrain과 PCG](https://dev.epicgames.com/documentation/unreal-engine/pcg-and-mesh-terrain-in-unreal-engine)는 Experimental이다. 그래프가 지형을 읽기만 하는지 직접 수정하는지 정한다. 돌출부 아래를 걷고 위와 아래에서 각각 투영한 점이 의도한 면에 닿는지 확인한다. 단순 경사면은 Landscape를 유지할 수 있다. 페인트 입력과 생성 결과는 별도로 관찰하고 다시 생성한 뒤 재실행해 위치를 비교한다. 프리뷰에서 본 0.281초를 대기 기준으로 쓰지 않는다.
- **바람 반응** — [5.8 초지 사례](../../analyze-unreal-development-cases/references/meadow-reuse-review.ko.md)에는 보행 기록은 있지만 바람 시험은 없다. 정지 화면 검토에는 표면 비교를 재사용할 수 있다. 플레이어가 지나갈 때 풀이 휘어야 한다면 [5.9의 실험 기능 Dynamic Wind](https://www.unrealengine.com/news/unreal-engine-5-9-is-now-available)에 앞서 대표 에셋이 변형을 지원하는지 확인한다. 같은 구간을 힘의 유무만 바꿔 걸으며 뿌리 고정, 원상 복귀, 길의 가독성과 GPU 시간을 비교한다. 변형할 수 없는 소스라면 에셋 선택부터 다시 검토한다.
- **성능** — [Nanite 컬링 개선](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes)과 [거리별 표시 제한](https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine#rendering)은 서로 다른 문제다. 프리뷰 숲은 대조군의 시간 편차가 컸다. 같은 경로에서 생성 수, 화면 전환, 메모리, GPU 비용을 따로 측정한다. 정식판 `LumenWorldCache.cpp`에서 프로젝트 셰이더 지원 기본값은 꺼짐, 품질 설정의 허용 기본값은 켜짐이었다. [World Cache](11-performance-scalability.md#comparing-lumen-world-cache-in-ue-59)는 플랫폼 지원과 하드웨어 레이 트레이싱도 필요하다. 실제 패스를 확인한 후 같은 빌드에서 최초 진입, 이동 중, 안정화 후를 비교한다.
- **화면 변화** — 방향광의 가상 섀도 맵은 Low와 Medium에서 Stochastic PCSS를 기본으로 사용한다. 재질을 고치기 전에 같은 등급에서 이동 중 그림자 경계를 비교한다. 기존 레이 트레이싱 기반 앰비언트 오클루전·반투명·스카이라이트 패스 의존성은 Lumen 대체 경로와 비교한다. Experimental인 Gaussian Splats로 건물 입면을 보여 줄 때도 옆에서 접근해 출입구 충돌을 확인하고 필요하면 메시 표현을 유지한다. [10장 렌더링](10-rendering.md#feature-maturity-and-rendering-readiness)

### 빌드와 배포

- **공유 캐시** — 5.9는 파일 시스템 캐시 리디렉션을 제거했다. 두 로컬 시험에서 ZenLocal 사용만 확인했다. 공유 캐시를 쓰는 팀은 실제 Zen Storage Server 또는 Unreal Cloud DDC 연결을 확인하고, 한 머신에서 만든 파생 데이터를 로컬 캐시가 빈 두 번째 머신에서 재사용하는지 본다. 예상 밖의 재생성은 캐시 키와 연결 경로부터 조사한다. 기존 엔진과 빌드 머신 설정을 한 쌍으로 보존한다.
- **[Lore](14-team-collaboration-source-control.md#trying-lore-in-ue-59)** — Experimental 플러그인으로 이전하기 전에 두 사람이 같은 바이너리 에셋을 수정하고 충돌 처리, 제출, 이전 버전 복구와 의존 맵 열기를 시험한다. 복구와 서버 운영 책임이 불확실하면 기존 시스템을 유지한다. 상태 조회 권한과 제출 권한도 구분한다.
- **엔진 소스 공개** — [Epic의 12월 10일 EULA 설명](https://www.unrealengine.com/news/whats-changing-in-the-unreal-engine-eula-with-5-9)을 기준으로 배포할 리비전과 수신자에게 적용되는 계약을 확인한다. 엔진 소스에 적용되는 EULA 사본과 적용 표시, 추가 제한 조건, 수정 포크의 독립 관리 표시를 검토한다. 제3자 코드와 Fab 콘텐츠, 바이너리는 각각 따로 확인한다. 프로젝트 패치만 필요한 배포라면 엔진 포크까지 포함할 필요가 없다. 이 핸드북 릴리즈에는 엔진 코드가 없다.
