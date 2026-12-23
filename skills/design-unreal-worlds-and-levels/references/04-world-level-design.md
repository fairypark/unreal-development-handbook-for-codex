# 04 — World & Level Design

## Purpose

Design playable spaces whose spatial composition, traversal, terrain, content, atmosphere, and production constraints support one coherent player experience.

## Decision contrast: World coverage versus a connected walking experience

**Evidence class:** constructed teaching scenario; no measured production outcome is claimed.

**Situation.** A large walking environment contains small settlements spread across its extent. An overview shows broad unused gaps even though each settlement has grounded buildings.

**Choice and reason.** Compare a hierarchy of substantial destinations, intermediate route experiences, terrain framing, and intentional quiet against the scattered layout. Judge usable space through approach, reveal, choice, and payoff; local building counts do not explain those relationships.

**When the choice changes.** Vehicle traversal, deliberate isolation, or a long panoramic approach can justify much larger gaps. More density everywhere can destroy orientation and release. Keep the requested world envelope unless a scope change is explicitly chosen.

**Smallest useful test.** Before dressing, test contrasting macro layouts in a playable blockout at the intended movement speed and camera. Use both whole-world views and ordinary route samples; measure meaningful change rather than adopt a universal time or distance rule.

## Intent

Build a place that works from movement and multiple viewpoints, not a hero-camera diorama. Turn subjective direction into observable spatial and visual targets before layout.

## Environment decisions

A lake might guide a walker by reflection or support a boat alongside a moving dock. The first choice depends on the return view. The second can fail with a beautiful reflection if the deck and the boarding test disagree. Start with the action, then select a [place or implementation concern](environment-design.ko.md) that could change the brief.

| Decision | Relevant field guide |
| --- | --- |
| What moves the player, and what only signals movement? | [Lakes, rivers, seas, coasts, surfing and waterfalls](water-environments.ko.md) |
| Where can the player see far enough to turn, climb or stop? | [Mountains, cliffs, canyons, deserts and dunes](terrain-relief.ko.md) |
| Which cover must survive a change of season, load state or quality? | [Forests, grasslands and wetlands](living-landscapes.ko.md) |
| Where do visibility, support and travel rules change relative to one another? | [Caves, underground worlds, entrances and terrain boundaries](terrain-transitions.ko.md) |

Carry the alternative, the condition that changes it and a small counterexample into the current brief. For instance, [StormSea](../../analyze-unreal-development-cases/references/stormsea.ko.md#contact) reduced short-period roll on a long hull. The same delay could erase the rider's chance to catch a wave. Try one crest before extending the beach. Test at the stage that can answer the question, using the existing [scope](#when-to-use) and [terrain review](#terrain-representation-review-before-broad-terrain-mutation) where applicable. This adds no approval or artifact.

## Fun model and experience density

The [sparse-world investigation](../../analyze-unreal-development-cases/references/16-case-studies.md#investigation-note-local-verification-without-a-convincing-whole-world) illustrates why these principles must change the next action. The rejected whole-world result was not rescued by existing local save and contact evidence; its proposed macro repair remained untested. Use the case to diagnose scale and priorities, not to copy a density value.

For broad work, inspect the ordinary whole-world view and the representative player experience before extending detail. The overview can expose missing macro relationships; it cannot establish perceived walking distance or payoff. A convincing local slice cannot establish the whole-world composition. Repeated local improvement without movement in the main outcome reopens the responsible design question within the existing workflow.

Level design is the design of a player's journey through space, not only the construction of a map. A level may be readable, beautiful, and technically correct yet still feel empty if it does not create meaningful questions, choices, actions, consequences, and rewards. Define the experience hypothesis before committing to broad spatial or asset production.

### Fun thesis

Record a short, testable statement for the level or route:

- **Core pleasure:** what the player should enjoy doing repeatedly;
- **Repeated verbs:** the actions the space should invite, vary, and escalate;
- **Player questions:** what the player wonders, pursues, or may intentionally defer;
- **Agency, risk, and recovery:** what choices matter, what can be lost, and how the player can recover;
- **Reward and next hook:** what pays off attention or effort and what creates the next decision;
- **Emotional rhythm:** where curiosity, challenge, tension, release, rest, and escalation should occur;
- **Failure hypothesis:** where boredom, confusion, repetition, or arbitrary obstruction is most likely;
- **Proof:** the smallest playable unit that could disprove the thesis.

The thesis is genre- and project-specific. Open-world exploration may emphasize curiosity, voluntary discovery, and layered rewards; a combat arena, stealth space, puzzle room, or narrative scene may require a different source of pleasure. Do not use visual spectacle, traversal completion, or difficulty as a substitute for evidence that the intended fun exists.

### POI ecology

A **point of interest (POI)** is a meaningful destination, event, interaction, or discovery that gives the player a reason to look, approach, choose, act, or return. A landmark helps the player orient; a POI creates curiosity or purpose. One object can be both, but they are not interchangeable.

Use a hierarchy to manage commitment and pacing rather than to force every space into the same density:

| POI scale | Design role | Typical evidence |
| --- | --- | --- |
| Large | Long-term orientation, destination, story or progression goal, or a cluster of smaller experiences. | The player can recognize its promise, understand a broad purpose, and form a route or return decision. |
| Medium | Mid-term objective, encounter, sub-area, story beat, or meaningful exploration branch. | The approach creates anticipation and the arrival produces an interaction, choice, or consequence. |
| Small | Short discovery, environmental clue, resource, micro-encounter, optional interaction, or local reward. | The player receives a legible payoff without requiring a disproportionate detour. |

For each important POI, record its scale, player question, approach and reveal, interaction or verb, risk, reward or outcome, next hook, expected time or distance, dependencies, and production cost. This makes density a content-and-experience decision rather than a count of props placed on a map.

### Experience density and the 40-second heuristic

Measure density as the time to the next **meaningful change**, not as the number of objects or a fixed distance. A meaningful change may be a visual reveal, interaction, choice, encounter, reward, narrative clue, new traversal affordance, or player-led discovery. Calibrate the interval against movement speed, camera, vehicle or mount use, fast travel, route visibility, player mastery, and genre.

The often-cited 40-second rule is a useful starting hypothesis for some open-world exploration routes, not a universal law. Do not fill the world mechanically every 40 seconds or convert the number into a mandatory physical radius. Deliberate quiet can provide scale, recovery, contrast, anticipation, or a chance to choose a direction; it needs an intentional role and should not become unobserved empty travel.

### Refusal and reward

Curiosity often grows when a POI is promised, partially withheld, and then paid off:

`promise or reveal → refusal or occlusion → partial re-reveal → approach choice → arrival and payoff`

Use terrain, structures, S-curves, elevation, gates, distance, sound, lighting, and player-controlled detours to control what is known and when. Refusal should create anticipation or a meaningful choice, not arbitrary obstruction. Test whether the player understands enough to remain curious, whether the route permits a chosen deferral or return when intended, and whether the eventual interaction or reward justifies the approach.

### Emotional rhythm and POI-unit proof

Annotate the route as a sequence of beats rather than only as geometry: curiosity, orientation, approach, challenge, tension, release, reward, and the next hook. Large, medium, and small POIs can support different beats, but their role must follow the project's fun thesis rather than a rigid template.

The cheapest credible playtest unit is usually not a whole world or a hero screenshot. It is a POI experience unit containing the approach, reveal or refusal, player choice or repeated verb, interaction or encounter, outcome or reward, and exit or next hook. Test this unit with boxes and placeholder behavior before spending on final assets. Then test several units in sequence to verify rhythm, optionality, and the absence of repetitive or unintentional empty travel.

## When to use

Use this workflow when a level, mission space, environment, or terrain change is expected to become production content. When an AI agent performs the work, the workflow record and stage order are mandatory even for a small level. A disposable experiment may combine adjacent gates in one reversible pass only when that choice is declared before mutation and every gate's question and evidence remains visible; combined is not skipped. For a level whose failure would strand significant art, audio, or technical work, keep the pauses explicit and evidence-based.

When the request is a local edit to an already accepted prototype baseline,
classify it as `BOUNDED_PROTO_EDIT` before invoking the broad level gates. This
mode reuses the current stage and its accepted predecessor evidence when the
plan-owned assumptions are unchanged; it does not promote the level or erase
the numbered stages. It is appropriate for explicit existing-Actor
Transform/scale edits and named existing-Actor deletions, not for creating,
regenerating, or redesigning spatial systems.

## When NOT to use

Do not interpret the sequence as a rigid one-pass waterfall or a fixed number of passes, and do not replace it with a tool-first sequence or retrospective checklist. Audio-first, vehicle, multiplayer, VR, systemic, and highly procedural experiences may need their defining risks in the first playable prototype. The rule is to move the expensive or experience-defining uncertainty earlier; for AI work, this flexibility changes how stages are combined, not the obligation to record and evaluate each stage.

Do not use the fast path when target ownership, route authority, protected
scope, baseline revision, or save state is ambiguous. Direct Landscape,
water/stream, bridge, zone-marker, fixed-camera, streaming, authoritative
route, Navigation/collision-source, or broad generated-content changes remain
on the relevant staged path. A local building move may use target-specific
grounding evidence, but inability to prove all required support corners is an
exit condition rather than permission to lower the grounding contract.

## Decision-ready brief

Record the fun thesis, core verbs, intended emotional rhythm, POI hierarchy, experience-density hypothesis, and curiosity/reward pattern alongside player fantasy, setting, scale, biome, era, weather, time, route length, target platform, performance budget, expansion directions, and construction provenance. Define the arrival, reverse, lateral, waterway/axis, elevation, route, and contact relationships that must be inspected, then assign the smallest set of fixed overview cameras that covers those relationships and the project's specific spatial risks; one hero overview is not a coverage plan. For each important view, identify focal anchors, depth layers, value hierarchy, horizon intent, spatial relationships, and prohibited failure imagery.

Record the actual height above local ground and FOV of the project's player tracking camera in the initial brief, and identify the intended runtime camera rig and configuration source when known. The height/FOV record supports a comparable static player-height proxy during early prototyping; it does not claim that boom length, socket or shoulder offset, pitch, SpringArm collision or retraction, or other runtime behavior has been matched. Exact rig authority begins at Stage 5 Playable Blockout. Do not substitute a convenient editor or overview camera for evidence reserved to the player camera.

### Collaborative requirements dialogue

Use a collaborative dialogue when a new environment, broad redesign, or visual-quality recovery request leaves important experience or image decisions open. Help the requester express what matters without requiring environment-art vocabulary or a complete specification. For an accepted local edit, inherit the existing brief and ask only about an unresolved choice that changes that edit's scope or result.

First extract explicit requirements from the request, approved references, existing brief, and relevant evidence. Keep confirmed decisions, proposed directions, reversible assumptions, and unresolved decisions distinguishable. Do not ask for information already supplied, replace an explicit preference with the agent's taste, or interpret a reference as authority for every object and unseen side.

Choose the next questions by their effect on the current decision. Ask a small batch of consequential questions, then adapt to the answers; do not present the entire brief as a mandatory questionnaire. Describe visible or playable consequences before asking for numerical settings or implementation choices.

| Decision to clarify when relevant | Plain-language question | Useful directions to explain |
| --- | --- | --- |
| Experience and emotional tone | What should the player feel and do on entering this place? | A calm route toward a reveal, an exposed tense crossing, or a sheltered gathering place; explain the route and visibility consequences. |
| Reference authority | Which part of the reference matters most: composition, materials, vegetation, atmosphere, or the subject? What should be avoided? | Separate the primary quality target from supporting references and prohibited readings; identify conflicts instead of averaging them. |
| View and focal hierarchy | What should attract attention first, and from which arrival or gameplay view? | An open landmark silhouette, a gradual reveal through foreground framing, or a broad panorama; preserve applicable runtime-camera authority. |
| Density and ecology | Should the route feel enclosed by vegetation or open with distinct clusters? Where should the image breathe? | Dense local colonies with clear gaps, layered edge growth, or a deliberately managed garden; relate strata and negative space to the focal point. |
| Surface and contact character | Should the path read as worn earth, loose gravel, wet stone, or another surface? Which close-up contacts matter? | Explain material scale, edge transitions, roots, debris, and support rather than treating the answer as a material-name request. |
| Asset feasibility and control | Must the result reproduce a particular shape, or can the direction adapt to available assets? Which parts should remain directly authored? | Explain kit adaptation, authored focal assemblies, and repeatable procedural areas; keep ownership, availability, and representative approval separate. |
| Scope and completion | Is the immediate target a concept, playable blockout, representative visual slice, or a wider production pass? Which constraints are fixed? | State the evidence and cost of each relevant scope; reuse existing platform, schedule, asset, and performance constraints. |

When the requester cannot yet choose, offer a small set of concrete alternatives and recommend one. Tie the recommendation to their stated intent, available evidence, and asset feasibility. For each alternative, explain its visible or playable result, main trade-off, and the observation that would test it. Use reference crops, diagrams, or small comparison concepts when they clarify the decision, with the required Korean review counterpart. Label unverified feasibility as unknown. Do not equate a detailed prompt, attractive concept, or recommended option with implementation or approval.

Translate the answer into an observable target in the existing brief: the intended reading, affected view or route, priority, protected requirements, applicable evidence, and remaining uncertainty. For example, "natural vegetation" can become "irregular colonies around rocks and tree shade, a readable route corridor, and deliberate openings toward the landmark." Derive numeric ranges later from scale, references, and representative trials; do not invent precision before the image or experience intent is understood.

If a missing decision would materially change the approved design, mutation authority, or required stage evidence, keep dependent work pending and continue only unaffected authorized work. For optional preferences, state a reversible assumption or proposed baseline and proceed within existing authority when appropriate; an unanswered question is not approval. When the requester delegates a routine choice, make and explain it without repeatedly requesting the same permission. Reopen an existing decision only when new evidence or changed intent invalidates its assumptions.

The dialogue should end with a brief the requester can recognize and a clear next decision or authorized experiment. Reuse the current stage record rather than introducing a new approval gate or one artifact per question. Verify that the selected direction has observable acceptance criteria and that proposals, assumptions, and missing evidence have not become confirmed facts. A Korean review version of this guidance is [environment-requirements-dialogue.ko.md](environment-requirements-dialogue.ko.md).

## Exploration and production modes

Keep two related loops distinct:

- **Exploration:** use disposable primitives, temporary materials, and placeholder cues to discover whether the space is fun, readable, and in scope. For an **outdoor map level-design prototype**, make a minimal **Landscape terrain** the actual playable floor by default after the terrain-representation review below, even when buildings, cover, route furniture, and other masses remain primitive. Do not replace it with a flat cube or plane merely to move faster: the early prototype must expose elevation, slopes, drainage, terrain transitions, grounding, and terrain contacts. If the target version and project configuration support Mesh Terrain, do not apply Landscape broadly before comparing the two representations and explaining the recommendation to the user or designated approver. If that review finds Mesh Terrain unsupported or unsuitable, Landscape remains the default. Diverge from the plan when playtest evidence disproves an assumption.
- **Production:** use explicit review gates, approved asset and material rules, owned dependencies, representative performance conditions, and retained evidence to scale a pattern that has already been proved.

The transition is not triggered by an attractive screenshot or personal confidence. Promote only when a representative slice demonstrates that the intended experience, visual language, asset families, production method, and technical budget can work together. A short segment can be production-ready while the rest of the level remains exploratory.

### Terrain representation review before broad terrain mutation

Landscape is a useful design default, not an unexamined mandate. Before a
broad terrain mutation, determine support in the actual project engine version,
build, and configuration. “The version supports Mesh Terrain” is not by itself
evidence that the project can use it: record feature maturity, prerequisites,
World Partition or streaming assumptions, target platforms, and the evidence
date. If Mesh Terrain is supported in that target context, the review is a
blocking sub-gate before broad Landscape application.

Compare the representations against the requirement that the terrain must
carry:

- topology: a heightfield is sufficient, or overhangs, tunnels, caves, and
  other genuinely three-dimensional relationships are required;
- world scale, partitioning, streaming ownership, editing scope, and source-
  control or collaboration cost;
- collision, navigation, water and drainage, material, route, and PCG
  dependencies;
- target-platform CPU/GPU/memory/streaming budgets, cook and package risk,
  and runtime evidence;
- feature maturity, team familiarity, fallback quality, rollback cost, and
  likely migration cost.

Record a `terrain_representation_review` before the first broad mutation. At
minimum it contains the engine/build and project configuration, feature status,
evidence date, terrain requirements, Landscape and Mesh Terrain fit/risk
findings, the evidence IDs used, the decision owner, the fallback, rollback,
and revalidation triggers. Use explicit recommendation states:
`PENDING_EVIDENCE`, `NOT_SUPPORTED`, `LANDSCAPE_RECOMMENDED`,
`MESH_TERRAIN_RECOMMENDED`, or `USER_DECISION_REQUIRED`.
Keep the recommendation state separate from the gate status: `PASS` means the
evidence is complete and the user or designated approver has recorded the
representation decision; it does not mean that Mesh Terrain was selected.

Support alone never selects Mesh Terrain. When the evidence favors Landscape,
explain why Mesh Terrain is not appropriate and keep Landscape as the default.
When the evidence favors Mesh Terrain, propose it and explain the experimental
or integration risks, the bounded comparison slice, and the fallback; keep
broad Landscape and Mesh Terrain mutation locked until the user or designated
approver records the decision. A local `BOUNDED_PROTO_EDIT` on already accepted
terrain does not reopen this review unless it changes the representation
assumption or protected terrain scope.

In UE 5.9, Mesh Terrain remains experimental. A PCG graph can read or write a mesh partition. For a passage below a ledge, decide whether the graph should sample the surface or own a terrain modification. On one copied section, compile gameplay geometry, walk the lower route and check which surface the graph hits from above and from inside. A test with points on two planes leaves streaming, clearance against irregular rock and packaged collision open. For an ordinary slope already served by Landscape, the extra ownership and rebuild cost may buy little. [Epic's PCG and Mesh Terrain guide](https://dev.epicgames.com/documentation/unreal-engine/pcg-and-mesh-terrain-in-unreal-engine) · [Preview observations](../../validate-unreal-production/references/13-production-pipeline.md#ue-59-megajam-preview)

### Bounded level-prototype iteration

Within the exploration loop, keep ordinary edits on a fast, reversible path.
Before a mutation, record the current stage, target world, unknown being tested,
allowed Actor or data scope, change and time budget, preconditions,
postconditions, save policy, and rollback target. Use a project-equivalent set
of explicit modes:

- **Bounded edit / `BOUNDED_PROTO_EDIT`:** modify existing, uniquely identified
  prototype content in one small batch. Explicit deletion of named existing
  prototype Actors is allowed only when the contract proves that the targets
  are not protected, generated, shared, or route-authoritative; do not
  silently spawn, wildcard-delete, rebuild, or save the map;
- **Diagnostic audit:** collect one batched structural snapshot and report diagnostics only;
- **Promotion review:** evaluate explicit structural, runtime, visual, and independent
  review evidence; do not recapture or rebuild to hide an evidence failure;
- **Maintenance rebuild:** run a broad reset or reconstruction only as a separate,
  explicitly confirmed operation with a checkpoint and recovery path.

#### `BOUNDED_PROTO_EDIT` entry and exit contract

Enter this mode only when the current world/level and accepted baseline are
known, the user has supplied an explicit target allowlist and save intent, the
targets have stable IDs/classes/ownership and expected pre-state, and a
compact protected snapshot can prove the identity of Landscape, water or
stream, bridges, zone markers, authoritative route/collision/navigation
sources, and relevant camera or streaming boundaries. The initial project
default may cap the batch at one level and eight existing Actors; project
policy may choose another bound, but semantic scope is more important than
Actor count.

The contract must state the local zone or envelope, allowed operation kinds,
wall-clock budget, rollback target, and whether a moved structure requires a
target-specific four-corner grounding check. A dirty level with unrelated
changes, an unresolved parent/child relationship, a wildcard or broad query,
an unknown route role, or a missing protected snapshot blocks entry.

Use one task-scoped context and this observable order:

`compact inspect → preconditions → serialized mutation → in-memory postcondition → save → persistence re-read`

The in-memory check must precede save unless the execution surface supplies an
atomic transaction with equivalent rollback semantics. The compact result
must identify changed/deleted targets, before/after Transforms, protected
snapshot comparison, save state, warnings, elapsed/call counts, and checks
not run. Do not capture a viewport or run PIE merely because the edit is
complete.

The operation result is separate from promotion. `operation_verdict` may be
`PASS`, `FAIL`, or `PENDING_EVIDENCE`; `promotion_verdict` remains unchanged.
Visual review, fixed-camera capture, independent review, PIE, full Landscape
inventory, and broad Area Composition Plan/Translation review are
`NOT_RUN_BY_CONTRACT` when they are outside scope—not evidence that the level
passed those gates.

Reuse the Area Composition Plan, Stage 2a Translation Contract, and current
stage only while their assumptions remain unchanged. Reopen the earliest
responsible gate when the edit changes terrain, water, a bridge approach,
authoritative route topology, zone-marker identity, typology-critical axis,
fixed-camera coverage, runtime collision/navigation, or a recorded
composition tolerance. If the operation times out or returns an empty,
ambiguous, or partial result, stop and audit the state before retrying.

Use one task-scoped Editor execution context, one inventory read, local request
validation, one serialized mutation transaction, one in-memory postcondition
audit, and one persistence re-read where the engine surface permits it.
Per-item discovery and repeated retries are process failures to diagnose, not
normal prototype behavior. On timeout or ambiguous transport, audit the
current level before continuing; never infer that the level is unchanged or
complete from a missing response. A diagnostic or bounded-edit result can be
healthy while the level remains `PENDING_EVIDENCE`; it does not authorize the
next broad placement batch or production promotion.

## Readiness for a production workflow

Treat consistent visual output as a measurable readiness threshold. Before adopting a heavier studio-style workflow, demonstrate that:

- the visual target reproduces across at least two representative contexts or viewpoints, including an ordinary area rather than only a hero shot;
- the approved asset, material, lighting, collision, and audio rules are documented and can be applied without ad hoc exceptions;
- the time, ownership, dependencies, and performance cost of a representative content unit are understood;
- the same playtest, visual capture, performance, and recovery checks can be repeated with comparable results;
- review, source-control, evidence retention, and rollback are practical for the current project scale.

Then analyze real production workflows for the control points they solve—briefing, ownership, review, asset readiness, integration, budgets, and recovery—and adapt those principles to the project. Copying a studio's vocabulary or pass order without matching its risks, team structure, or toolchain creates ceremony rather than production reliability.

## Concept-to-production workflow

The following sequence turns the proposed pauses into scoped decisions. A gate freezes only the assumptions it names; later evidence may reopen an earlier gate when those assumptions change.

### Mandatory AI execution contract

When an AI agent creates or materially changes a level, world, environment, terrain, route, POI, or map-wide dressing, it **MUST** execute the stages below as an ordered sequence of evidence gates. This is an execution contract, not a retrospective checklist. Tool success, a rendered screenshot, or agent confidence never authorizes the next stage by itself.

Before the first mutation, the agent must create or update an inspectable workflow record containing:

- the work class (`DISPOSABLE_EXPERIMENT` or `PRODUCTION_INTENDED`) and scope;
- the current stage, the approved predecessor artifact or baseline, and the stage objective;
- required artifacts, evidence conditions, hard failures, owner or approver, and rollback target;
- allowed mutations and the exact version or change set that the next gate will review;
- for level composition work, the Stage 2a translation-contract identifier and version, its broad-placement lock state, the conditional dependent-strata strategy decision when source and dependent layers are in scope, and the source, plan, prototype, camera, and deviation-record versions currently in force;
- for blockout promotion, the independent reference-fidelity review state, reviewer identity and separation from the builder, evidence-packet version, applicable rubric and hard failures, iteration history, elapsed and remaining budget, reported delay issues, and the exact downstream-stage lock state;
- for blockout-cube retirement, every cube or primitive's stable identity, plan and trace IDs, disposition (`REPLACE`, `RETIRE`, or `RETAIN_INTERNAL_SKELETON`), visual authority, retained support or collision duty, enclosure or render state, verification evidence, and downstream-stage lock state;
- for concept-led content work, the Stage 2b Concept-to-Asset Readiness Contract identifier and version, the `ASSET_PLAN_READY`, `VISUAL_SLICE_READY`, and `PRODUCTION_DRESSING_READY` lock states, unresolved blocking demands, acquisition authority, and the exact selected candidate versions currently in force.

The agent must start at Stage 1, or resume at a later stage only when an existing artifact and approval record prove that every predecessor gate passed. Existing level content without stage evidence is not proof of completion and must be audited or reconstructed before further promotion.

At every stage, the agent must:

1. state the stage it is executing and the decision it is trying to prove;
2. perform only the mutations needed for that stage;
3. verify the stage's required evidence under the stated test conditions;
4. record `PASS`, `FAIL`, `PENDING_EVIDENCE`, or `INVALID_EVIDENCE`;
5. advance only on `PASS` and an explicit promotion decision; otherwise stop, revise the responsible earlier stage, or request the missing approval or evidence;
6. preserve the baseline, failed attempts, generated outputs, and factual change scope so the gate can be reopened or rolled back.

The numbered stages are always represented in the record. A small or disposable level may combine adjacent stages in one reversible pass, but it may not silently skip a stage or promote downstream work while one of its questions is unanswered. When a later change invalidates an accepted assumption, reopen the affected stage, preserve the previously accepted version, and re-run the dependent evidence. At the feedback pauses named below, absence of the required user or designated-approver response remains `PENDING_EVIDENCE`; it is not permission to continue.

| Order | Required handoff before promotion |
| --- | --- |
| 1. Concept and intent review | Decision-ready brief, non-goals, constraints, unresolved questions, and recorded intent feedback. |
| 2. Area Composition Plan review | A versioned, recorded plan package exposes floor-plan/footprint, node/connectivity, and annotated top-down functions without requiring one file per view type. Once those plan-view functions are inspectable, but before any side/elevation profile is produced or the package scope is finalized, a recorded `vertical_information_assessment` decides whether top-down evidence is sufficient for terrain relief, multi-level circulation, cliffs/overhangs/tunnels/bridges, sightline occlusion, and architecture-terrain vertical relationships, and communicates the result and basis to the user or designated approver. `INSUFFICIENT` makes named side/elevation profiles required package components; `SUFFICIENT` records the omission reason and alternative evidence; `PENDING_EVIDENCE` keeps the gate locked. The package also records zone boundaries and stable IDs, terrain elevations and steps, primary circulation, rivers and bridges, building footprints and typology hierarchy, a risk-covering stable-ID `DIAGNOSTIC_ONLY` overview set, the player-camera height/FOV proxy, and the planned runtime-rig source. No prototype geometry or broad asset placement is authorized before this gate passes. |
| 2a. Reference-to-Prototype Translation Gate | A machine-readable source registry and authority order, zone-level quantitative composition contracts, a planned traceability map for every prototype array/proxy group/route/terrain or water change, an explicit floor-plan spatial lock, camera-specific comparison rules, tolerance and hard-failure rules, and an explicit broad-placement decision. Stage 2 `PASS` alone never authorizes prototype placement. |
| 2t. Terrain Representation Review | A versioned comparison of Landscape and Mesh Terrain when the target context supports Mesh Terrain, including topology, streaming, collision/navigation, PCG, target-platform, maturity, fallback, rollback, and owner evidence. Broad terrain mutation remains locked until the recommendation and user/designated-approver decision are recorded. |
| 2b. Concept-to-Asset Readiness Plan | A machine-readable demand registry traced to the approved concept, zones, and Stage 2a requirements; project and ownership-confirmed inventory findings; candidate, acquisition, authoring, procedural, outsourcing, fallback, and concept-revision routes; license, compatibility, dependency, cost, and authority risks; and an `ASSET_PLAN_READY` decision. This plan may release cheap prototype work, but it never authorizes a purchase, download, install, migration, Visual Slice, or production dressing. |
| 2c. Post-Design Blank-Level Observation Baseline | Stage 1 Concept and Intent, Stage 2 Area Composition Plan, Stage 2a translation, and the applicable Stage 2b asset-plan decision are `PASS` before any blank-level lighting, sky, atmosphere, fog, exposure, or post-process mutation. The verified diagnostic baseline then makes the first geometry comparable and readable without claiming final lighting approval. |
| 3. Experience prototype | Runtime evidence for one POI or encounter unit, including approach, player question, choice or verb, payoff, next hook, and the live zone marker that identifies its area. |
| 4. Terrain and macro blockout | The fixed overview set proves whole-area composition, terrain relief, axes, water/bridge relationships, and risk coverage; auxiliary static player-height/FOV views reject gross scale, width, slope, and occlusion failures without claiming exact runtime-rig or fine-composition authority. |
| 4a. Route authority and corridor contract | Inspectable route source of truth, ownership, surface provider, clearance, grade, and corridor validation. |
| 5. Playable blockout and feedback gate | Playtest evidence from the representative player controller and actual runtime camera rig for traversal, authoritative camera behavior, scale, readability, pacing, collision, boundaries, POI flow, and recovery, followed by a `PASS` from the separate independent blockout reference-fidelity supervisor. Stage 6 remains locked until both the concept-art and floor-plan fidelity review and the playable evidence pass. |
| 5a. Blockout-cube visual-retirement gate | A complete disposition inventory proves that every blockout cube or primitive is replaced, retired, or retained only as a fully hidden non-visual skeleton with an explicit support or collision duty. Any exposed face or production-material promotion is a hard failure and keeps Stage 6 locked. |
| 6. Visual feasibility slice | A `VISUAL_SLICE_READY` decision plus representative visual and experience evidence captured through the actual runtime camera rig, with the exact staged or project-native asset versions, asset density, composition, material, lighting, collision, streaming, and budget evidence. |
| 7. Production meshing and dressing | A `PRODUCTION_DRESSING_READY` decision for the exact zones and asset families, approved substitutions, preserved spatial contracts, chunk evidence, deviation records, and a complete zone-marker inventory proving every production area remained identifiable through final placement. |
| 8. Layered lighting and audio integration | Functional and final integration evidence for navigation, mood, interaction feedback, and propagation or occlusion risks. |
| 9. Collision, polish, and release validation | Final runtime, collision, performance, streaming, persistence, packaging, accessibility, and recovery evidence. |

### 1. Concept and intent review

Treat concept art as a direction hypothesis and an intent contract, not as a complete 3D blueprint. Translate it into a brief containing:

- player fantasy, emotional arc, setting, time, weather, and cultural or biome signals;
- the fun thesis, repeated player verbs, intended emotional rhythm, and the evidence that would disprove them;
- focal hierarchy, silhouette language, palette, material response, depth layers, and the views that must work;
- what the player must notice, what may remain ambiguous, and which visual readings are prohibited;
- during concept and plan work, the lighting direction expressed through concept
  artifacts and written lighting intent rather than installed or tuned blank-level
  lighting Actors;
- rough scale cues, asset or technology constraints, construction provenance, and unresolved questions.

Pause for user or stakeholder feedback here. The review question is not merely “is the image beautiful?” but “does this written interpretation preserve the intended experience, priorities, and limits?” Record corrections before layout work begins.

### 2. Area Composition Plan review

Between the concept view and the first cube prototype, create a versioned **Area Composition Plan** as an inspectable evidence package. The package must expose the footprint/floor-plan, connectivity/node-map, and annotated top-down functions needed to review the area, but it does not require one file per view type. Those functions may share one annotated sheet, occupy separate pages or layers in one artifact, or link separately versioned artifacts. Any required side/elevation profile may likewise be integrated or separate; preserve stable component IDs, versions, and cross-references so a reviewer can identify the evidence for each decision. Record the package path or identifier, component inventory, version, status, reviewer, and source concept in the workflow record.

#### Vertical-information assessment and conditional profiles

After the plan-view functions are inspectable, but before authoring any side/elevation profile or finalizing the plan-package scope, record a `vertical_information_assessment`. Evaluate whether the annotated top-down view and other already approved evidence can verify each material vertical risk without inference:

- terrain high/low relationships, height bands, slopes, terraces, steps, drainage, and grade transitions;
- multi-level circulation, stacked routes, vertical clearance, and transitions between playable levels;
- cliffs, overhangs, tunnels, caves, bridges, and other overlapping or concealed three-dimensional relationships;
- sightline, reveal, and occlusion relationships whose blocking height or vertical overlap controls the experience;
- foundations, retaining conditions, entrances, floor levels, and the vertical relationship between architecture and terrain.

For each applicable risk, record the controlling source or requirement, the review question, the top-down evidence and measurement basis, remaining ambiguity, and evidence IDs. Set `top_down_sufficiency` to `SUFFICIENT`, `INSUFFICIENT`, or `PENDING_EVIDENCE`, and set `profile_requirement` to `NOT_REQUIRED`, `REQUIRED`, or `PENDING_EVIDENCE` consistently:

- `INSUFFICIENT` requires one or more named side/elevation profiles. Identify the section line, viewing direction, zones and relationships covered, scale or measurement basis, and acceptance question before creating them; the profiles become required Stage 2 package components.
- `SUFFICIENT` does not require a profile. Record why it would add no material validation value and map every applicable vertical risk to alternative evidence such as contours, spot heights, slope/clearance annotations, and bridge-deck or tunnel-clearance callouts.
- `PENDING_EVIDENCE` locks side/elevation production, package finalization, and Stage 2 promotion until the missing source, measurement, or decision is supplied. Continue only the plan-view refinement or evidence gathering needed to resolve the assessment. Do not resolve uncertainty by automatically drawing an arbitrary profile or by silently omitting one.

Before any side/elevation production or package-scope finalization begins, explain the assessment result, risk findings, proposed profile scope or omission reason, and alternative evidence coverage to the user or designated approver, and record that communication in the workflow. This pre-production explanation scopes the artifact; it does not replace the later Stage 2 plan feedback or approval. A side/elevation profile is therefore a conditional evidence component, not a universal deliverable and not necessarily a separate file.

This assessment does not select Landscape or Mesh Terrain and does not satisfy or bypass Stage 2t **Terrain Representation Review**. When broad terrain mutation is in scope and the target context supports Mesh Terrain, the representation comparison and user/designated-approver decision remain independently blocking even if the plan package contains profiles.

After the assessment and communication are recorded, the plan package must make these contracts inspectable before decorating or building:

- zone boundaries, stable IDs, anchors or bounds, roles, and semantic colors;
- terrain height bands, absolute or relative elevations, terraces, slopes, steps, drainage, and other vertical transitions;
- arrival, primary circulation, optional loops, objectives, player verbs, encounter or rest roles;
- rivers, creeks, water boundaries, bridge locations, crossing roles, banks, and approach transitions;
- landmarks, reveals, sightlines, occlusion, readable openings, gates, and recovery paths;
- POI hierarchy, player questions, approach/reveal/payoff beats, optional deferral or return, and the experience-density hypothesis;
- building footprints, entrances, orientation, negative space, courtyard or street relationships, and a named typology hierarchy from primary landmark to supporting structures;
- a source-artifact inventory covering the concept images, top-down plans, any side/elevation views required or used by the assessment, and composition references that govern the plan, with stable IDs, versions, approval states, authority scopes, priority, and any unresolved conflict;
- a fixed overview-camera set whose members have stable IDs, roles, `DIAGNOSTIC_ONLY` authority, and a coverage matrix for arrival, reverse, lateral, waterway/axis, elevation, and project-specific spatial risks; use the smallest set that closes the identified blind spots rather than one hero overview or an arbitrary fixed count;
- auxiliary fixed player-height cameras bound to the recorded height above local ground and FOV for gross scale, route-width, slope, and occlusion checks, plus the intended runtime camera rig and its Stage 5 configuration source when known;
- foundations, boundaries, streaming cells, and expansion directions;
- approximate scale, route timing, content cost hotspots, and the assumptions that the blockout must test.

Pause again for feedback. Ask whether the package makes the whole-space allocation legible, whether the vertical-risk assessment is credible, and whether the required profiles or recorded alternative evidence close every applicable risk. The plan should be understandable to someone who did not author it, and it should make the whole-space role allocation visible before construction cost rises. If the role or placement of a major area is unclear in the plan package, more detail in three dimensions will usually hide rather than solve the problem. Treat a missing, unrecorded, or `PENDING_EVIDENCE` plan, vertical assessment, required profile, or alternative-evidence mapping as a mutation lock: do not create the first cube or graybox volume and do not start broad final-asset placement. A plan `PASS` releases work only to Stage 2a; it does not release content-bearing prototype geometry. This gate may be lightweight for a disposable experiment, but it may not be reconstructed retrospectively from geometry that already exists.

For a typology-critical precinct, state the required reading as a sequence, hierarchy, negative-space pattern, and prohibited silhouette. Building envelopes that merely match approximate size do not pass. For a palace, require the legible gate -> outer court -> middle gate -> central courtyard -> main hall axis, with the courts and supporting halls reinforcing the ceremonial hierarchy. If the composition reads as a fortress or castle because of a dominant keep, tower-like blocks, a monolithic plinth, or continuous high defensive walls, record a hard failure and return to the Area Composition Plan before adding detail.

### Persistent zone identification contract

Define the zone registry in the Area Composition Plan, before prototyping begins. Give every major area a stable machine-readable ID, numeric review ID, reviewer-facing name, ASCII fallback, gameplay or production role, bounds or anchor, semantic color, and marker owner. The IDs must survive proxy replacement, asset renaming, streaming changes, and production chunking.

Create the live zone markers before the first prototype geometry mutation. Use obvious editor/debug-only labels, billboards, text, TargetPoints, volumes, or a dedicated debug Data Layer that cannot be mistaken for production geometry. Store them in a dedicated folder or layer, tag them consistently, and exclude them from shipping visuals and performance evidence unless the project explicitly needs runtime wayfinding. Format every visible marker with the numeric ID plus the ASCII fallback, for example `03 PALACE PRECINCT`; a localized name may be added but never replaces the fallback. Empty glyphs, clipped labels, or locale-dependent text without the numeric ASCII form fail the marker gate.

Keep every marker visible and inspectable throughout experience prototyping, terrain and macro blockout, playable blockout, the visual feasibility slice, and all production meshing and dressing. Proxy replacement or asset-placement batches must not delete, hide, rename, or move the markers. Overview or arrival evidence must identify all zones; zone-local evidence must show the active zone name, and scale-sensitive building evidence should also include an agreed player-scale reference.

Do not retire zone markers merely because production assets make the areas look recognizable. They may be removed or disabled only after Stage 7 asset placement is complete, the zone inventory matches the approved plan, every zone has placement and reverse-view evidence, and an explicit cleanup decision is recorded. Default to retaining inexpensive editor-only markers through final release validation when their presence does not interfere with evidence.

### Staged camera-evidence contract

Record every fixed validation camera in the Area Composition Plan and keep its stable ID, role, evidence class, transform source, height above local ground, FOV, and covered spatial relationships inspectable. Camera evidence has three distinct authority levels:

- **Overview diagnostic set, Stages 2–4:** use multiple fixed overview or bird's-eye cameras as the primary evidence for whole-area composition, terrain high/low structure, axes, circulation, water crossings and bridge approaches, footprint overlap, and marker coverage. The minimum set is risk-based: it must cover arrival, reverse, lateral, waterway/axis, elevation, and any project-specific relationship that another view leaves ambiguous. One camera may cover several roles when the coverage matrix proves it; a single hero overview fails whenever it leaves a required relationship untested. Label every overview `DIAGNOSTIC_ONLY`.
- **Static player-height proxy, Stages 2–4:** bind auxiliary fixed views to the brief's player tracking-camera height above local ground and FOV; where terrain height changes, preserve the same local-ground relationship rather than a convenient world Z. Use these views to reject grossly implausible building scale, route width, slope presentation, or occlusion. They are minimum plausibility checks, not an exact simulation of a runtime rig, and they do not authorize detailed player-view composition, final readability, final scale, or typology approval.
- **Actual runtime camera rig, Stage 5 onward:** at Playable Blockout, use the representative player controller and the real runtime camera rig—for example, `BP_ThirdPersonCharacter` and its `FollowCamera`/SpringArm chain—as the authority for player-camera evidence. Record the rig asset or class, configuration version, boom length, socket or shoulder offset, pitch behavior, SpringArm collision and retraction, and other project-relevant behavior. From the Visual Feasibility Slice onward, judge player readability, asset density, and visual composition through this rig under representative movement and camera states. A fixed player-height proxy may support comparison but cannot substitute for runtime capture.

Overview evidence can find a macro problem and is the principal way to review prototype-wide spatial relationships, but it can never prove what the player sees or understands. `DIAGNOSTIC_ONLY` does not make the overview set non-gating: it may pass or fail the Stage 2–4 macro relationships assigned to it, while remaining unauthorized for player-camera claims. At every stage, exclude overview cameras from player-visibility, landmark-readability, scale, or typology approval; promotion of those questions requires the stage-authorized player-camera evidence. During Stages 2–4, do not spend prototype effort precisely composing scenery or detail to a player proxy whose runtime offsets, pitch, collision, and retraction have not yet been validated.

### 2a. Reference-to-Prototype Translation Gate (blocking)

An approved Area Composition Plan describes intent, but it does not by itself define what a builder must place. Before the first content-bearing prototype mutation, translate the approved references and plan into an inspectable **Reference-to-Prototype Translation Contract**. Use the bundled [JSON Schema](reference-to-prototype-translation.schema.json) and [template](reference-to-prototype-translation.template.json), or a project-owned equivalent that preserves the same fields, identifiers, gate semantics, and validation rules. The contract has two lifecycle phases: `PRE_PLACEMENT`, which authorizes or blocks broad placement, and `POST_MUTATION_AUDIT`, which compares the realized prototype with the same approved contract after a composition-changing batch.

#### Source registry and authority

Inventory every concept image, annotated plan, floor plan, side or elevation view, composition reference, and written direction used to control the prototype. Each source record must include a stable ID, artifact path or external identifier, media type, version, approval state, approving authority, authority scopes and applicable zone IDs, priority within each scope and zone, and the exact crop, page, layer, or annotation used. Authority scopes should distinguish at least footprint and density, circulation, elevation, water and bridges, typology and hierarchy, silhouette, and atmosphere or shade when relevant.

Do not silently average contradictory sources. Record the conflict, the controlling source and scope, the overridden source, the decision owner, and the resolution. Only approved sources may control a placement decision. An unapproved source may remain as context, but its non-authoritative status must be explicit. If the controlling source, version, crop, approval, or priority changes, mark the translation evidence stale and reopen Stage 2 or Stage 2a before continuing.

#### Zone-level quantitative composition contract

For every stable zone ID, extract bounded targets from the controlling sources and state the measurement basis, estimate confidence, and allowed deviation. Use ranges where an image supports only an estimate; do not invent false precision. Every zone contract must cover:

- built-footprint occupancy relative to a declared denominator such as buildable zone area;
- building-mass and roof-mass count ranges, including the rule for what constitutes one mass;
- typology composition and primary/supporting hierarchy, expressed as count or share ranges;
- street or courtyard frontage continuity, building-gap ranges or distributions, and intentional breaks;
- primary-route, secondary-route, and alley widths, corridor continuity, junctions, and reserved clearances;
- relative or absolute height bands, terraces, steps, grade transitions, and skyline order;
- water bodies, banks, crossings, bridge count or role, approach geometry, and continuity, or an explicit `NOT_APPLICABLE` reason;
- important shaded or enclosed spaces that must remain spatially legible, intentional open or empty spaces that must remain unbuilt, and the relationship each serves;
- required focal hierarchy, reveal or occlusion relationships, negative-space patterns, and prohibited silhouettes.

Aggregate Actor count is only a supporting diagnostic. It cannot pass this gate when zone distribution, footprint, frontage, gaps, preserved shade or voids, hierarchy, route continuity, or a prohibited silhouette fails. Counts that fall within range also fail when they are concentrated in the wrong zone or arranged with the wrong spatial rhythm.

#### Prototype traceability map

Create a planned trace entry before mutation for every prototype array, repeated placement set, architecture proxy group, route or alley, water or bridge proxy, reserved void or shade volume, and Landscape height or surface change. Each entry needs a stable prototype element ID, element kind, owning zone IDs, implemented source-requirement IDs, planned bounds or anchor, implementation rule, owner, lifecycle state, and later the realized Actor, spline, Landscape layer, component, folder, Data Layer, or generated-member inventory. A grouped trace entry may cover a deterministic array only when its member count, ordering or keys, bounds, and generation version are inspectable; an opaque folder label is not traceability.

The traceability map connects the source artifact to a normalized requirement, the requirement to the Area Composition Plan feature, and the plan feature to the realized prototype element:

`source artifact -> source requirement -> zone/plan feature -> prototype element -> evidence and deviation record`

For outdoor prototypes, keep the minimal Landscape as the playable floor and trace terrain height, terrace, bank, and route-surface changes to their source requirements. A cube-only architecture-proxy policy applies to building and roof masses, not to the ground: it does not authorize replacing the Landscape with a cube plane. Persistent zone markers are evidence infrastructure, not architecture proxies; retain their stable IDs and lifecycle independently and never consume or delete them during array replacement.

#### Floor-plan spatial lock during blockout

Once an Area Composition Plan or floor plan passes, treat that exact approved version as the authoritative spatial baseline for every Experience Prototype, Terrain and Macro Blockout, and Playable Blockout mutation until a replacement version is formally approved. The Stage 2a contract must preserve the plan coordinate frame, origin, axes, units, and scale together with stable feature and zone IDs; planned bounds, anchors, orientations, footprints, entrances, route centerlines and widths, terrain height bands, water and bridge positions, required open or negative spaces, and declared sightline, occlusion, sequence, and hierarchy relationships. If the plan does not provide enough spatial information or tolerance to test a requested blockout element, keep placement locked and repair Stage 2 or Stage 2a first.

Before each content-bearing blockout mutation, bind every requested element or deterministic group to its plan feature ID, zone ID, trace entry, planned bounds or anchor, orientation or route rule, and allowed deviation. Unmapped or freehand blockout placement is prohibited, including placement described as temporary, exploratory, or convenient. Exploration may use a different candidate plan version, but it may not bypass plan ownership or mix unapproved spatial assumptions into the accepted blockout.

After each serialized mutation batch, re-query the realized Actors, components, splines, Landscape or terrain data, and generated members. Compare stable transforms, bounds, footprints, entrances and orientations, spline control points and widths, surface elevations, zone containment, required void occupancy, and recorded spatial relationships with the approved plan and its tolerances. A batch passes only when every content-bearing result is mapped and every applicable spatial check passes; Actor count, tool success, or an attractive camera view cannot substitute for plan conformance.

If any element is unmapped, placed in the wrong zone, or outside the approved tolerance or relationship, mark the batch `FAIL`, set `broad_placement_authorized` to false, preserve the last accepted baseline and failed candidate, and stop the next blockout mutation. Repair or revert the implementation to the approved plan, or formally reopen Stage 2 and Stage 2a, approve a new plan version, and regenerate every affected trace and dependent check before continuing. Do not revise the plan retrospectively to make already-built geometry appear compliant. Playtest evidence may justify a plan change, but it must pass that change-control path before more blockout placement.

#### Conditional dependent-strata strategy gate

When the approved scope includes two spatially dependent strata, such as rocks or hardscape plus grass or ground cover, complete a `Dependent-Strata Strategy Gate` as part of Stage 2a before the first relevant generator, Foliage, or batch-placement mutation. The gate must record `CONSIDERED`, the selected mode (`VIDEO_DISTANCE_EXCLUSION`, `MASK_OTHER`, `DIRECT_AUTHORED`, or `PENDING_EVIDENCE`), the decision reason, source authority, dependency order, units, clearance, transition band, validation method, and status. If the strata are not in scope, record `NOT_APPLICABLE` rather than silently omitting the consideration.

`VIDEO_DISTANCE_EXCLUSION` is appropriate when the source hardscape has a stable final or conservative footprint and the dependent layer should clear or approach it. `MASK_OTHER` is appropriate when a route, Landscape region, volume, or another declared spatial rule is the real authority. `DIRECT_AUTHORED` is appropriate for exploratory, hero-specific, or intentionally hand-composed placement. Use `PENDING_EVIDENCE` when bounds, scale, ownership, units, or platform constraints are unresolved. A missing, unrecorded, or non-passing applicable strategy gate keeps the relevant generator and dependent placement locked, even when the general Stage 2a gate has otherwise passed. Reopen the strategy gate when the source mesh, footprint, transforms, graph, generation mode, terrain, or exclusion rule changes.

#### Placement lock and promotion decision

Before Stage 2a `PASS`, allowed mutations are limited to evidence infrastructure that cannot be mistaken for layout content: fixed cameras, persistent zone markers, measurement aids, empty organizational containers, and reversible test probes that are explicitly excluded from the prototype inventory. Content-bearing prototype placement remains locked.

Set `broad_placement_authorized` to true only when all of the following are true:

- Stage 2 passed against the exact recorded Area Composition Plan version;
- the source registry is complete, controlling authority is approved, and every relevant conflict is resolved;
- every zone has a complete quantitative contract and project-specific tolerance or hard-failure rule;
- all planned arrays, proxy groups, paths, water or bridge features, voids, and terrain changes have trace entries with no orphan requirement or unmapped placement group;
- every applicable dependent-strata strategy has `CONSIDERED`, a selected mode and reason, a declared source authority and dependency order, and a `PASS` status;
- overview and player-camera evidence responsibilities are separated and their fixed comparison conditions are recorded;
- the Stage 2a status is `PASS`, the approver and decision time are recorded, and the rollback target is recoverable.

A missing trace table, a qualitative-only density direction, an unapproved reference, an unresolved source conflict, an empty tolerance record, or a contract/schema error leaves the stage `PENDING_EVIDENCE`, `INVALID_EVIDENCE`, or `FAIL` and keeps broad cube placement blocked. Do not reconstruct a passing contract from a dense prototype after the fact.

#### Same-condition deviation audit and reopening

After every composition-changing prototype batch, update the same contract to `POST_MUTATION_AUDIT` and record the source, plan, translation-contract, prototype, and camera versions. Preserve a reference/plan/prototype comparison rather than replacing the previous capture:

- **Fixed overview comparison:** from each assigned `DIAGNOSTIC_ONLY` camera, compare an identified reference crop or diagram, the aligned plan view, and the prototype capture under the same camera transform, crop, projection, resolution, and measurement basis. Use this evidence only for assigned macro questions such as footprint, zone density and distribution, frontage, gaps, hierarchy, terrain bands, axes, water and bridges, shade and void preservation, and silhouette. When a perspective concept cannot be geometrically aligned, state which qualitative relation it controls rather than claiming pixel equivalence.
- **Actual player-camera comparison:** beginning at Stage 5, capture the representative player controller and runtime rig at stable route samples and states. Compare perceived distance, enclosure, occlusion and reveal, route and alley continuity, landmark hierarchy, clearance, and recovery. Record rig class or asset, configuration version, transform or route sample, boom, offset, pitch, and collision or retraction state. Overview evidence cannot substitute for these claims.

For every measured or binary requirement, record planned value or relation, observed value or verdict, allowed deviation, evidence IDs, result, and reviewer. Reuse the same relevant camera and test conditions for pre-change and post-change evidence. A changed composition remains `PENDING_EVIDENCE` until this audit is complete. Any out-of-tolerance metric, lost shade or intentional void, hierarchy reversal, route discontinuity, or prohibited silhouette is a hard failure even when total Actor count matches.

When the audit fails, set `broad_placement_authorized` to false, preserve the last accepted baseline and failed candidate, and reopen the earliest responsible stage. Reopen Stage 1 or 2 when reference intent or the plan is wrong, Stage 2a when extraction, authority, tolerance, or mapping is wrong, and the relevant prototype stage when implementation drifted from a correct contract. Re-run every dependent camera and zone check before restoring `PASS`; a local repair capture cannot silently promote the whole level.

#### Compatibility and migration

This gate adds evidence; it does not replace the existing Landscape, route-authority, persistent-zone-marker, or staged-camera contracts. A project may serialize the same semantics in JSON, YAML, a Data Asset, a database, or another typed system, but it must retain stable IDs, versions, authority, quantitative ranges, traces, comparison conditions, gate states, and reopening behavior. Record the project format and schema version in the workflow record.

For a legacy prototype that already contains geometry, do not claim that a reconstructed contract predates placement. Freeze further broad placement, preserve the existing prototype as a `LEGACY_UNVERIFIED` candidate outside the accepted baseline, rebuild the source registry and zone contracts from approved artifacts, map the existing proxy groups and terrain or route changes, and run the same-condition deviation audit. Keep the gate `INVALID_EVIDENCE` or `PENDING_EVIDENCE` until the reconstruction and audit are explicitly approved. If controlling sources, plan versions, or comparable cameras cannot be recovered, return to Stage 1 or 2 rather than promoting the legacy geometry by appearance.

### 2b. Concept-to-Asset Readiness Plan (staged lock)

Stage 2a defines **what the level must express and where**. Stage 2b defines **which asset families and supply routes can express it credibly at production scale**. Create a machine-readable **Concept-to-Asset Readiness Contract** using the Content & Asset Architecture chapter's [JSON Schema](../../design-unreal-content-architecture/references/concept-to-asset-readiness.schema.json) and [starter template](../../design-unreal-content-architecture/references/concept-to-asset-readiness.template.json), or a project-equivalent format that preserves the same demand, candidate, authority, license, dependency, readiness, and reopening semantics.

Extract demand from the approved source requirements by production function rather than by copying every visible object name. Cover the families needed for hero silhouettes; structural and roof kits; entrances, corners, endings, foundations, stairs, and elevation transitions; routes, bridges, banks, and water edges; boundaries, traversal and gameplay affordances; terrain contacts; ecology layers and hardscape; materials and surface variation; ordinary set dressing and narrative signals; and lighting, VFX, audio, animation, or interaction content when they carry the intended experience. For every demand, record stable demand, source-requirement, and zone IDs; role and priority; scale and expected use; minimum useful variation; modular, reverse-side, contact, and transition requirements; visual and technical constraints; acceptance evidence; owner; due stage; and fallback.

Search project-native content and ownership-confirmed team or marketplace libraries before proposing a new purchase. A public listing, search result, remembered entitlement, or available download button is only candidate evidence. Keep these states distinct:

`DISCOVERED -> OWNERSHIP_VERIFIED -> ACQUIRED_TO_STAGING -> REPRESENTATIVE_APPROVED -> PRODUCTION_APPROVED`

Record `REJECTED` or `BLOCKED` candidates and their reasons. An owned asset may still fail the engine, platform, renderer, material, scale, modularity, collision, navigation, skeleton or rig, LOD or Nanite, memory, streaming, plugin, dependency, license, cook, reverse-view, or integration-cost requirements. A large pack does not pass by advertised asset count; inspect how many required production functions and variants it actually covers.

Give every unresolved demand an explicit route: reuse project content, use an ownership-confirmed library candidate, request a new acquisition, author or kitbash, build procedurally, outsource, approve a substitute, or reopen the concept and plan. Record price only as one part of total cost alongside integration, cleanup, storage, shader or derived-data, validation, maintenance, dependency, and replacement effort. Never store account secrets, cookies, payment data, or credentials in the contract.

Use three separate decisions so asset uncertainty is retired at the right cost:

- **`ASSET_PLAN_READY`:** required before Stage 3. Every approved demand has a coverage record, sourcing route, owner, budget boundary, due stage, acceptance evidence, and fallback. Candidates or exact files may still be missing when their acquisition or authoring path is explicit and does not invalidate the concept. This decision allows cheap experience prototype and blockout work only.
- **`VISUAL_SLICE_READY`:** required before Stage 6. Every family needed by the representative slice is project-native or acquired to a recoverable staging boundary, has resolved entitlement or provenance, license and compatibility, and has passed the declared representative checks. Authorize only the named slice, demand IDs, candidate versions, and zones.
- **`PRODUCTION_DRESSING_READY`:** required before Stage 7. Every production-blocking demand is `PRODUCTION_READY` or has an approved concept or scope waiver; selected candidates are production-approved; acquisition and authoring actions due for production are authorized and complete; dependency, performance, storage, cook, collaboration, replacement, and rollback evidence passes. Authorize only the exact contract version, zones, and asset families.

Approval of a plan is not approval to purchase, download, install, migrate, enable a plugin, outsource work, or upload content. Those external or state-changing actions require separate explicit authority and recovery conditions. Likewise, `VISUAL_SLICE_READY` does not imply map-wide dressing. Reopen Stage 2b when the concept, plan, source authority, target platform, engine or rendering context, selected candidate version, license, dependency graph, acquisition authority, budget, or representative evidence changes. If no viable family can preserve a blocking concept requirement, return to Stage 1 or 2 rather than accepting an immediately available but structurally wrong substitute.

### 2c. Post-Design Blank-Level Observation Baseline Gate

Treat the installation or modification of key lights, sky contribution,
atmosphere, fog, exposure, and post-process state as implementation mutation,
not as a substitute for deciding the level concept or floor plan. A newly
created blank world may be created, saved, and inspected read-only before the
design is complete, but its observation lighting remains mutation-locked.

Release that lock only after Stage 1 Concept and Intent and the Stage 2 Area
Composition Plan have `PASS`, and after Stage 2a and the applicable Stage 2b
decision pass. Then, before the first content-bearing primitive, terrain, route,
architecture, or dressing mutation, establish a readable observation baseline.
This is not a demand for decorative or final lighting. It is a shared measurement
condition that must make player scale, silhouettes, foreground/midground/
background separation, contacts, seams, depth, and open-versus-closed
boundaries judgeable before geometry begins.

Inventory the current key light, ambient or sky contribution, atmosphere, fog,
exposure or post-process, diagnostic camera and FOV, viewport or render mode,
scalability and weather state, and approved human-scale reference. Preserve and
record an intentional, task-approved authored setup rather than replacing it
merely because the level is new. Otherwise create the smallest observation rig
that can provide the required readability: normally a key light, ambient or sky
contribution, locked exposure, a fixed player-height camera, and the scale
reference. Add atmosphere, fog, or local fill only when it is required for
diagnosis. Store project-specific values in the Visual Recipe or workflow
record; the Handbook does not prescribe universal lighting numbers.

Capture and inspect one player-height diagnostic frame. Actor creation does not
pass this gate. Re-read the effective light, exposure, camera, and saved-world
state, and keep geometry mutation blocked when clipped whites, crushed blacks,
or flat gray washout prevents the reviewer from separating floor, walls,
ceiling, depth layers, contacts, seams, or enclosure. Record the inventory,
property readback, scale-reference identity, camera and render state, frame
evidence, decision, approver, and rollback target.

For A/B experiments or repeated variants, treat the observation baseline as a
common controlled condition rather than an independent variable. Freeze the
same light classes, counts, transforms, intensity and color, sky, atmosphere,
fog, exposure, post-process, camera transform and FOV, aspect ratio, show flags,
scalability, weather, settlement state, and scale-reference treatment. A local
fill is allowed only when it is symmetric, recorded, and unable to hide gaps,
leaks, exposed proxies, floating contacts, or world void. Exclude baseline
setup time, calls, and Actor count from the variant construction timers and
report them as common overhead. If the baseline changes, invalidate and
recapture both conditions from the same cameras.

An intentionally dark authored target may retain its final mood setup while a
separate, clearly labeled `DIAGNOSTIC_ONLY` observation pass tests structural
readability; that pass cannot approve beauty or release quality. A declared
lighting-neutral or unlit structural audit may use an Unlit or false-color view
with locked exposure instead of adding lights. Record the purpose, scope,
approver, evidence class, camera and render mode, and restore target for either
exception. No exception permits fog, darkness, highlight clipping, or a changed
camera to conceal a structural failure.

For quantitative evidence, record the baseline Actor inventory and property
readback, exposure state, camera/FOV/aspect and render-state equality, common
setup elapsed time/calls/count, and project-defined luminance percentiles or
clipping ratios when available. For qualitative evidence, judge human scale,
surface separation, depth layers, silhouettes, contact shadows, rear closure,
seams, world void, floating contact, and whether fog conceals defects. Missing
baseline evidence, auto exposure that is not controlled, asymmetric variant
lighting, a one-sided fill, changed camera or aspect, a crushed or clipped
frame, or Actor creation claimed as proof is a blocking failure. If geometry
already exists, mark only the pre-baseline visual evidence `INVALID_EVIDENCE`,
establish the baseline, and repeat the affected visual stage; preserve timing
only when its independence from the baseline is explicitly bounded and
reported.

### 3. Experience prototype before full blockout

Only after the recorded Area Composition Plan, Stage 2a translation gate, Stage 2b `ASSET_PLAN_READY` decision, and Stage 2c post-design observation baseline pass, select one representative POI or encounter and build the cheapest playable version of its experience unit: approach, question or reveal, refusal or occlusion, player choice or repeated verb, interaction, outcome or reward, and exit or next hook. Use boxes, semantic materials, temporary effects, and placeholder behavior. Create or verify the persistent zone marker before adding the first prototype geometry, keep it visible in the review evidence, and bind every new proxy group, path, or terrain change to its planned trace entry and approved floor-plan feature. Asset-plan approval does not require final assets here; unresolved supply work remains visible while the prototype tests experience and space cheaply.

Test the fun thesis, not only the geometry. Observe whether players understand what they are curious about, choose to approach or defer, experience anticipation or tension, receive a worthwhile payoff, and know what to do next. Record time to meaningful change and the role of any intentional quiet section. If the unit is weak, revise the thesis or spatial plan before building the whole route. For a small level, this gate may be combined with the next blockout step, but its evidence and approval question should remain explicit.

Pause for user or designated approver feedback after the unit has runtime evidence. A visual preference cannot promote an experience that has not yet demonstrated its player question, choice, and payoff.

### 4. Terrain and macro blockout

Build the terrain and large spatial masses first: height bands, ridges, valleys, terraces, drainage, route transitions, skyline, boundaries, and major volumes. The approved floor-plan spatial lock governs their zone, bounds, orientation, route, height-band, water, crossing, and negative-space relationships; blockout is the implementation and test of that layout, not permission to improvise a different one. Use simple materials or semantic colors only when they communicate function, threat, ownership, or navigation. Do not use final props to compensate for a weak macro structure.

After each composition-changing batch, complete the Stage 2a post-mutation audit before the next broad batch. Verify realized member inventories against the traceability map and compare zone distribution, density, footprint, frontage, gaps, height bands, routes, water and bridge relationships, preserved shade and voids, hierarchy, and prohibited silhouettes against the recorded tolerances. A whole-map Actor total or an attractive overview cannot close this audit.

After the `PASS`ed Terrain Representation Review, use the selected terrain
representation for this stage. If the review selects Landscape, keep its
extent, resolution, material, and detail deliberately cheap and use it as the
source of truth for the playable height field, route elevation, slopes,
grounding, and terrain contacts. If the review selects Mesh Terrain, use the
approved bounded representation and validate its partition, compiled/runtime
surface, collision, navigation, and PCG contracts before broad expansion. In
both cases, place temporary architecture and other blockout volumes on the
approved surface; a flat cube or plane is not a substitute for the terrain
assumptions being tested.

Use the fixed overview set as the primary Stage 4 evidence. Compare its stable arrival, reverse, lateral, waterway/axis, elevation, and project-specific views to verify the whole-area arrangement, terrain relief, route hierarchy, bridge and water relationships, major occlusion, and risk coverage. Add or reposition a camera when the coverage matrix exposes a blind spot; do not force a fixed camera count, and do not accept a single hero overview merely because it is attractive.

Then use auxiliary fixed views at the recorded player-camera height above local ground and FOV to reject building scale, route width, slope presentation, or occlusion that is obviously implausible. These checks are intentionally coarse. Do not fine-tune scene composition or detail to the player proxy, and do not claim exact gameplay-camera, final readability, final scale, or typology approval before Stage 5. A level that works only from an intended beauty camera has not passed macro validation, and every overview remains `DIAGNOSTIC_ONLY` even though the overview set is the primary macro-composition diagnostic.

### 4a. Route authority and corridor contract (blocking sub-gate)

Treat a route as a spatial contract, not as a collection of visual strips, cubes, or debug lines. Before architecture and dressing are approved, define:

- named origins, destinations, branches, and optional loops;
- an ordered centerline represented by a spline, a typed segment graph, or another inspectable source of truth;
- intended width, slope limits, head and capsule clearance, surface provider, grade transitions, stairs or landings, and ownership;
- the objects and systems that must consume the route, such as review visualization, playable ground, collision or navigation, and procedural exclusion masks.

A spline is useful for continuous centerlines, bends, and branching relationships, but it is not a universal replacement for authored stair, landing, or terrain-transition modules. Choose the representation that preserves topology and the relevant traversal semantics. Derive route previews, exclusion masks, and automated corridor checks from the same authoritative source whenever possible.

Keep three responsibilities distinct: route intent data, review visualization, and the actual playable or walkable surface. A `NoCollision` semantic strip or a spline debug line can communicate intent, but neither proves that a player can traverse the route or that the production scene visually carries it. A route gate must state which of these responsibilities has been approved.

Validate a route as a continuous corridor rather than only at its endpoints. Sample intermediate surfaces and grade, test an expanded corridor or representative capsule against architecture, boundaries, props, and headroom, and report blockers by ownership and lifecycle state. Use simple bounds as an early filter, not as the sole proof of traversal.

### 5. Playable blockout and feedback gate

Translate the approved Area Composition Plan and Stage 2a translation contract into a playable rough draft made from the approved terrain representation, simple boxes, temporary ramps, doors, cover, obstacles, encounter placeholders, and other functional volumes. Keep every content-bearing element under the approved floor-plan spatial lock and reject unmapped or out-of-tolerance placement before playtest. Use the representative player controller and actual runtime camera rig—for example, `BP_ThirdPersonCharacter` and its `FollowCamera`/SpringArm chain—plus representative gravity, speed, and collision. Record the rig asset or class and configuration version and verify project-relevant behavior such as boom length, socket or shoulder offset, pitch, and SpringArm collision or retraction. This is the first gate with authority to approve exact gameplay-camera behavior and the perceived distance, enclosure, occlusion, route continuity, scale, visibility, readability, and typology observations that depend on it. Add these runtime results to the translation contract's post-mutation deviation records; overview metrics remain macro diagnostics. The blockout may include rough lighting, shape or color language, and functional audio cues, but it should not be burdened with decorative detail.

Play in the runtime, not only by flying an editor camera. Test at least:

- scale, capsule and camera clearance, slopes, jumps, climbs, cover, and traversal transitions;
- runtime camera distance and offsets, pitch behavior, SpringArm collision or retraction, shoulder-side assumptions, and representative near-wall, doorway, slope, and occlusion cases;
- movement, grounding, collision, route grade, and terrain contacts on the approved terrain surface that will carry the prototype's outdoor traversal;
- primary route, optional loops, wrong turns, objective readability, pacing, and recovery after failure;
- landmark recognition, sightlines, occlusion, reveal timing, boundaries, unreachable shortcuts, and reverse views;
- POI-unit flow from approach and question through reveal or refusal, player choice, interaction, outcome or reward, and the next hook;
- time to meaningful change, intentional quiet sections, repeated-beat variation, and the player's ability to defer or return where the design allows it;
- representative gameplay or interaction placeholders, loading or streaming assumptions, and obvious performance risks.

Use self-playtests for fast correction, informed critique for design diagnosis, and fresh-player tests for wayfinding and expectation. Pause for user or designated approver feedback only after the evidence package is complete. Approval should state which blockout version is accepted, which decisions are frozen, and which risks remain. A failed gate returns to the plan or blockout; it does not advance to final dressing.

#### Independent blockout reference-fidelity supervision (blocking)

Before Stage 6 or any later production stage, submit the completed Stage 4 and Stage 5 blockout to a separate independent supervisor that is read-only and separate from the builder. The builder may prepare factual evidence but may not write the supervisor's verdict, reveal a desired score, defend the implementation inside the review packet, or self-approve a failed result. If an independent supervisor is unavailable, keep `BLOCKOUT_REFERENCE_FIDELITY_REVIEW` at `PENDING_EVIDENCE`, report the delay immediately, and do not substitute a self-review for promotion.

Give the supervisor the exact approved concept-art and Area Composition Plan versions, source authority and translation contract, floor-plan conformance and deviation records, fixed overview captures, Stage 5 runtime-camera captures and route samples, the applicable rubric and hard failures, the previous equivalent packet, and the factual change scope. Ask it to judge both forms of fidelity:

- **Concept-art fidelity:** major massing, silhouette, focal hierarchy, foreground/midground/background structure, reveal and occlusion, scale relationships, negative space, dominant terrain and architecture rhythms, and every prohibited visual reading that blockout can credibly test;
- **Floor-plan fidelity:** zone position and bounds, footprint and orientation, entrances, circulation and route widths, height bands, water and crossings, preserved voids, spatial sequence and hierarchy, and every declared tolerance or relationship;
- **Playable fidelity:** whether the runtime camera and traversal preserve the intended distance, enclosure, choice, pacing, readability, recovery, and POI flow rather than merely matching a top-down diagram.

“Sufficiently convincing” is not builder confidence, a high aggregate score, or one attractive view. It means the independent supervisor records an explicit `PASS` for the exact blockout and evidence versions, every applicable rubric category meets its predeclared floor, every hard failure is absent, reference conflicts are resolved, and the fixed overview and runtime-camera evidence agree with the plan-conformance record. Any `FAIL`, `PENDING_EVIDENCE`, or `INVALID_EVIDENCE` keeps Stage 6 and all downstream placement locked.

On `FAIL`, require an evidence-grounded defect list, the weakest visual or spatial system, regressions, and one bounded next change. The builder repairs that system, changes one major variable per pass, preserves the failed candidate, recaptures the same cameras and runtime samples, and sends a new neutral packet to the independent supervisor. Repeat the repair-capture-review loop until the independent result is `PASS`; neither elapsed effort nor improvement relative to a weak predecessor is promotion evidence.

When repeated materially distinct repairs do not remove the same blocking defect or the evidence shows no credible convergence, suspend further broad mutation and perform a root-cause analysis. Separate implementation drift, builder capability, asset or proxy limits, terrain or route representation, tool or capture failure, invalid evaluator behavior, and platform or budget constraints from contradictory, underspecified, or infeasible concept-art and floor-plan requirements. If the sources are the responsible constraint, record `DESIGN_REVIEW_REQUIRED`, preserve the attempt history, and reopen Stage 1, Stage 2, and Stage 2a as applicable to review a concept-art or floor-plan redesign. Do not weaken the rubric or rewrite the plan merely to turn the current geometry into a pass. If implementation is responsible, retain the approved sources and repair the implementation path instead.

Before the loop, record an iteration and time budget plus expected capture and review latency. Report any material delay to the user or designated owner immediately when discovered, without waiting for the budget to expire: supervisor unavailability, tool timeout or unstable Editor state, stale or invalid evidence, broken camera comparability, unresolved reference conflict, missing asset or representation capability, repeated no-improvement verdicts, or a forecast that the agreed budget will be exceeded. The report must state the cause, impact, current gate and lock state, elapsed time and attempts, safe work that can continue, recovery options, and any decision required. Immediate reporting does not authorize skipping the independent gate.

#### Blockout-cube visual-retirement gate (blocking)

Blockout cubes and other primitives are design instruments, not a cheap production art kit. They may remain in the level only when they continue to serve as an internal spatial skeleton or an explicitly recorded support or collision proxy. Their survival in the Actor hierarchy does not give them visual authority, and assigning a production material to an exposed primitive does not convert it into a production-ready surface.

Before Stage 6, inventory every blockout cube and primitive by stable Actor or component identity, owning zone, plan feature, Stage 2a trace entry, current visual and collision state, and intended production duty. Assign exactly one disposition:

- **`REPLACE`:** transfer the approved footprint, bounds, orientation, route clearance, and trace identity to a production-approved visual asset or authored system, then remove or disable the superseded visual proxy;
- **`RETIRE`:** remove or disable the primitive after proving that it no longer owns required spatial, collision, navigation, support, measurement, or traceability responsibilities;
- **`RETAIN_INTERNAL_SKELETON`:** keep the primitive only as a non-visual internal skeleton, support, or collision proxy. Record the retained duty and owner, and keep the primitive fully enclosed by production geometry or non-rendering in every declared runtime state.

`RETAIN_INTERNAL_SKELETON` never authorizes an exposed face, a production finish material, a decal-bearing final surface, a visible silhouette, or reliance on the cube's shading as part of the intended image. Do not disguise unfinished production meshing by assigning stone, plaster, metal, wood, terrain, or other finish materials to blockout geometry. The production visual surface must come from the approved asset family or authored visual system, while any retained cube remains only hidden structure.

Validate the disposition from the Stage 5 runtime camera, the fixed overview set, required reverse and contact views, and representative streaming, LOD or HLOD, visibility, occlusion, and variant states. Inspect the boundary between production geometry and retained skeletons for exposed corners, gaps, seams, z-fighting, unexpected shadows or reflections, and silhouette contribution. A single visible or material-finished blockout primitive is a hard failure. Keep `BLOCKOUT_CUBE_VISUAL_RETIREMENT=FAIL`, `PENDING_EVIDENCE`, or `INVALID_EVIDENCE`, and keep Stage 6 and every downstream stage locked until the exact candidate records `PASS`.

When replacement would break the floor-plan lock or a needed proxy duty, preserve the accepted blockout and repair the replacement plan rather than exposing the cube as a shortcut. Carry the original plan feature and trace IDs into the replacement or retained skeleton record so later collision, navigation, support, and cleanup work cannot silently delete spatial intent. If the intended production look truly depends on primitive exposed surfaces, return to concept and asset planning; do not reinterpret existing blockout geometry as final art after implementation has begun.

### 6. Visual feasibility slice before map-wide assets

Before committing the broad asset budget, require both `BLOCKOUT_REFERENCE_FIDELITY_REVIEW=PASS` and `BLOCKOUT_CUBE_VISUAL_RETIREMENT=PASS` for the exact candidate, plus a Stage 2b `VISUAL_SLICE_READY` decision for the exact demand IDs, candidate versions, and zones that the slice will test. Then build a small **visual feasibility slice** (also called a golden or representative slice). It should contain the route transition, focal landmark, foreground/midground/background structure, boundary or reverse view, contact conditions, and the asset families that will dominate the final level. Use the exact project-native or staged candidate versions named by the readiness contract, real or representative materials, lighting, collision, target platform settings, and the Stage 5-approved runtime camera rig. Include enough repetition to expose kit weakness, not only a hero asset. A placeholder may clarify a remaining boundary, but it cannot supply readiness evidence for the demand it replaces.

The slice must also preserve one representative experience unit: an approach, a question or reveal, a player verb or choice, an outcome or reward, and a next hook. A slice that looks convincing but does not demonstrate the fun thesis has only retired visual risk, not level-design risk.

This slice answers a different question from the graybox: can the team reproduce the intended visual quality consistently, at an acceptable cost, with viable pivots, scale, kit coverage, transitions, contacts, reverse sides, materials, LOD or Nanite behavior, collision, streaming, dependencies, and frame-time or memory budgets? Judge readability, asset density, foreground/midground/background balance, ordinary repetition, and player-facing visual composition through the actual runtime rig under representative camera states. Validate more than one required gameplay view and at least one ordinary, non-hero area. The overview set may still diagnose macro drift but cannot approve these player-facing qualities. Record which candidates become `REPRESENTATIVE_APPROVED`, which remain conditional, and which are rejected. If the slice fails, repair the visual language, asset kit, material rules, supply route, or pipeline before scaling. Do not spend map-wide art effort to defend an unproven direction.

### 7. Production meshing and dressing

Do not begin production meshing or dressing until Stage 2b records `PRODUCTION_DRESSING_READY` for the exact contract version, zones, demand IDs, and selected candidate versions. Replace approved proxies with those production-approved asset families while preserving the spatial contract: zone distribution, footprint, density ranges, frontage and gaps, shade and intentional voids, hierarchy, route width and continuity, floor height, sightlines, landmark position, camera clearance, collision intent, and boundary behavior. Keep both the Stage 2a traceability IDs and Stage 2b demand/candidate IDs through substitution, and record deliberate deviations instead of allowing them to accumulate invisibly. Do not expose or material-finish a retained blockout cube as a shortcut during substitution; `RETAIN_INTERNAL_SKELETON` remains non-visual through every production batch. Use procedural systems for repeatable placement and hand authorship for hero composition, transitions, exceptions, and story detail.

Promote in zones or representative chunks. Place large POIs and their route relationships first, then medium and small POIs according to the approved beat sheet and density hypothesis. Each chunk should be checked for demand coverage, selected candidate versions, contacts, transitions, repetition, reverse views, route readability, meaningful-change timing, POI payoffs, dependencies, and budget drift before the next chunk multiplies the same pattern. When a real asset reveals a structural or supply problem, return to the blockout, kit rule, readiness contract, or source plan instead of hiding it with local props.

Keep the persistent zone markers and stable zone IDs throughout every replacement and placement batch. Stage 7 cannot pass while a planned zone lacks its marker, a marker no longer matches its approved anchor or bounds, or the zone cannot be identified in overview and local evidence. Marker retirement is a separate recorded cleanup action after asset placement completion; it is never an implicit side effect of deleting blockout Actors.

### 8. Layered lighting and audio integration

Do not postpone all sound until the end. Use a functional audio scaffold during blockout when footsteps, interaction feedback, spatial cues, ambience, or a landmark signal affect navigation or pacing. If audio is a core mechanic, it belongs in the first playable slice. Add final sound effects, ambience, music, and mixing after the layout and art are stable enough that placement and context will not be discarded.

Likewise, after the concept, floor plan, translation, and applicable asset-plan gates pass, use the Stage 2c diagnostic baseline and later rough lighting to test readability and mood; perform final lighting after the asset and material pass. Lighting and audio may guide the player, but neither should be used to conceal a blockout that cannot guide the player through its geometry and spatial language.

### 9. Collision, polish, and release validation

Collision is continuous whenever geometry or traversal changes; the final pass is an audit, not the first collision test. Verify walkable and blocked expectations, capsule and camera clearance, slopes, ledges, climb or jump affordances, physics interactions, navigation, water or terrain boundaries, audio occlusion, and the absence of invisible blockers that contradict player expectation.

When a trial, repair or completed level changes the next design choice, [return its result and limits to that decision](../../analyze-unreal-development-cases/references/16-case-studies.md#learning-from-a-level). Failed and inconclusive tests can be useful here.

Polish then combines visual detail, lighting, VFX, final audio, animation or interaction feedback, accessibility, performance and scalability, streaming, persistence, packaging, and cleanup. A polish pass may close a known issue, but it cannot convert an unvalidated layout into a validated level. Reopen the responsible gate when a polish change alters route, readability, collision, or performance assumptions.

## Spatial structure

- Establish primary circulation, optional loops, reveals, landmarks, boundaries, and sightlines.
- Use coherent low, circulation, and elevated terrain roles rather than decorating one plane.
- Shape macro terrain before architecture and dressing; add mid-scale banks, terraces, drainage, routes, and foundations before micro detail.
- Grade building sites deliberately or author retaining, pier, or stepped support that visibly carries the load.
- Reserve expansion terrain with plausible elevation, drainage, boundary silhouettes, and streaming behavior.

## World-scale streaming contract

Treat World Partition as a data-management and streaming architecture decision, not as a synonym for an open world or a default project setting. Use it when world size, collaboration, runtime loading, or large-scale content generation justify the added ownership and validation work. Keep smaller or tightly authored spaces on a simpler level structure when partitioning would add more coordination cost than it removes.

Define the contract before production scale:

- **Streaming sources:** player movement, teleportation, vehicles, fast travel, cinematics, and any non-player source that must pre-load a destination.
- **Grid and cell intent:** what each grid is allowed to contain, its expected memory and I/O cost, and why its size matches the visibility and gameplay scale rather than a template default.
- **Actor loading policy:** which actors are spatially loaded, always loaded, or grouped by references, and how those choices affect persistence and failure recovery.
- **Data Layer ownership:** which editor or runtime state belongs in a Data Layer, who owns transitions, and how layer changes affect gameplay, art, audio, and save state.
- **Far-field representation:** the HLOD and reserve-content plan for distant views, including the evidence needed to prove that a streamed-out region still reads correctly.
- **Collaboration boundary:** how One File Per Actor, generated outputs, source control, review, and rollback interact with the world structure.

Connect the contract to procedural generation. A PCG graph that emits actors into a partitioned world must preserve the intended Data Layer and HLOD ownership; otherwise generation may succeed while streaming, visibility, or production review is wrong. Test the world as a sequence of loaded, loading, and unloaded states rather than judging only a fully loaded editor view.

## Asset readiness and representative proof

Use the Stage 2b Concept-to-Asset Readiness Contract as the source of truth for demand coverage and selected candidates. Inspect final-scale terrain, architecture, vegetation, water-edge, transition, contact, ordinary repetition, boundary, and focal asset families before map-wide production. Judge appearance, family completeness, variation, pivot, scale, material compatibility, LOD or Nanite behavior, collision intent, dependencies, streaming and memory cost, integration effort, and reverse-side quality. An owned or downloaded pack is not ready until the exact selected version passes its declared scope.

Prove one representative gameplay segment before scaling. A useful golden slice is often tens of metres rather than an entire district, but its size must represent the actual route, terrain transition, POI approach-to-payoff unit, focal content, selected asset families, contacts, materials, lighting, boundary, reverse view, and ordinary repetition. Do not preserve a fixed number when project scale demands another representative unit. Promote candidates from `REPRESENTATIVE_APPROVED` to `PRODUCTION_APPROVED` only after the complete production scope, dependency, performance, license, cook, collaboration, maintenance, and rollback risks are resolved.

## Full layout and ecology

Scale validated systems while preserving local variation, route readability, focal hierarchy, intentional open space, and the intended emotional rhythm. Plan large POIs and long-term destinations before filling in medium and small experiences, but allow player choice and quiet space to break a uniform pattern. Use procedural systems for repeatable spatial logic and hand authorship for hero composition, transitions, exceptions, and story detail. Finish backs, secondary routes, arrival boundaries, water banks, foundations, and views away from the focal camera. Recheck each production chunk when asset substitution changes sightlines, contacts, sound propagation, performance, or the approach and payoff of a POI.

## Feedback pauses are scoped decisions

User feedback is most useful when the question is narrow enough to answer and the artifact is concrete enough to inspect:

- **Concept pause:** Is the player fantasy, emotional tone, visual priority, and non-goal correctly understood?
- **Plan pause:** Are the fun thesis, POI roles, player questions, routes, landmarks, beats, density, and boundaries arranged as intended, and does the recorded vertical assessment justify either the required side/elevation profiles or their omission with complete alternative evidence?
- **Translation pause:** Have the approved references been converted into zone-level ranges, hierarchy and negative-space rules, traceable prototype groups, fixed comparison conditions, and an explicit placement decision without unresolved authority conflicts?
- **Asset-plan pause:** Have concept requirements been converted into functional asset-family demands, and does every demand have an owned, acquired, authored, procedural, outsourced, fallback, or concept-revision route with explicit authority, risk, owner, and due stage?
- **Experience pause:** Does a cheap POI unit produce the intended question, choice, tension, payoff, and next hook with placeholders?
- **Blockout pause:** Has a separate read-only independent supervisor found the blockout sufficiently faithful to the approved concept art and floor plan, with no hard failure, after reviewing the fixed overview and runtime-camera evidence? If not, which single system must the builder repair before the same-condition review repeats?
- **Blockout-cube retirement pause:** Does the complete disposition inventory prove that every cube is replaced, retired, or retained only as a fully hidden non-visual skeleton, with no production-material shortcut or exposed face in any declared view or runtime state?
- **Visual-slice pause:** Do the exact staged asset candidates reproduce the representative quality bar and POI experience, expose enough ordinary repetition and kit transitions, and remain affordable and repeatable?
- **Production review:** Are the production-approved asset families, deviations, dependencies, license scope, integration cost, and remaining risks still within the approved contracts?

Do not ask a late visual review to decide an unresolved spatial question. If a later request changes a frozen assumption, explicitly reopen the affected gate and preserve the previous accepted version for comparison.

## Validation checklist

- Fun thesis, repeated verbs, player questions, emotional rhythm, and a falsifiable experience hypothesis.
- POIs have a purpose, hierarchy, approach, reveal or refusal, interaction, outcome or reward, and next hook.
- Meaningful-change intervals are intentional and calibrated to the actual movement and camera context; no mechanical 40-second filler.
- Refusal and reward are legible, tension and release have an intended rhythm, and optional deferral or return works where promised.
- Traversable terrain, route width, slopes, stairs, capsule clearance, boundaries, and spawn intent.
- Route topology, named connections, authoritative surface ownership, intermediate grade samples, continuous corridor clearance, headroom, and the distinction between intent visualization and playable surface.
- Coherent foreground, midground, and background from representative directions.
- Architecture-ground, wall-terrain, water-bank, vegetation-hardscape, and assembly contact.
- No world voids, exposed reserve edges, placeholders, uniform scatter, or unfinished reverse sides.
- Material scale, lighting hierarchy, cultural and biome coherence.
- Concept, Area Composition Plan, Reference-to-Prototype Translation, Concept-to-Asset Readiness, blockout, and visual-slice gates have explicit evidence, approvers, and rollback targets; the spatial plan and translation contract existed and passed before the first content-bearing cube, and the asset plan passed before the Experience Prototype.
- In every newly created blank level, lighting, sky, atmosphere, fog, exposure, and post-process mutation remained locked until the concept, floor plan, translation contract, and applicable asset-plan gates passed; the Stage 2c observation baseline then passed before the first content-bearing geometry.
- The Area Composition Plan is a versioned package whose component inventory exposes footprint/floor-plan, node/connectivity, and annotated top-down functions without requiring separate files for each label; each component has a stable identifier or cross-reference.
- After plan-view evidence is inspectable and before side/elevation production or package-scope finalization, the workflow records and communicates a `vertical_information_assessment` with per-risk sources, questions, measurement bases, ambiguity, and evidence IDs. `INSUFFICIENT` includes the named, scoped side/elevation profiles; `SUFFICIENT` includes an omission reason and alternative-evidence mapping for every applicable vertical risk; `PENDING_EVIDENCE` blocks Stage 2.
- The Area Composition Plan records zone boundaries and stable IDs, terrain elevations and steps, primary circulation, rivers and bridges, building footprints and typology hierarchy, the source-artifact inventory and authority order, a stable-ID `DIAGNOSTIC_ONLY` overview-camera set, its relationship/risk coverage matrix, auxiliary player-height/FOV proxies, and the planned runtime-rig source.
- The Stage 2a contract validates against the bundled schema or a documented equivalent and records source IDs, versions, approval and authority scopes; the dependent-strata strategy consideration and selection when applicable; zone-level density, mass-count, typology, occupancy, frontage, gap, route-width, elevation, water/bridge, shade/void, hierarchy, and prohibited-silhouette requirements; measurement bases; tolerances; and hard failures.
- Every prototype array, repeated set, architecture proxy group, route, water or bridge proxy, reserved shade or void, and Landscape change has a stable trace from source requirement through plan feature to realized inventory; no orphan requirement or unmapped broad placement exists.
- The exact approved floor-plan version remains the authoritative spatial baseline through blockout; every content-bearing batch records plan feature and zone IDs, compares realized transforms, bounds, routes, terrain, voids, and relationships with declared tolerances, and stops subsequent placement on any unmapped or out-of-tolerance result.
- The Stage 4 and Stage 5 candidate has an independent `BLOCKOUT_REFERENCE_FIDELITY_REVIEW` result from a read-only supervisor separate from the builder; only an explicit `PASS` for the exact concept, plan, blockout, camera, and evidence versions unlocks Stage 6.
- Every failed blockout review preserves the candidate, records the weakest system and one bounded next change, repeats same-condition capture and independent review, and keeps all downstream stages locked until the reference-fidelity gate passes.
- Repeated non-converging repairs have a root-cause analysis that distinguishes implementation, asset, tool, capture, evaluator, platform, and budget failures from contradictory or infeasible source design; any source-design cause records `DESIGN_REVIEW_REQUIRED` and reopens the responsible concept, plan, and translation gates.
- Material delay issues are reported immediately with cause, impact, current lock state, elapsed time and attempts, safe parallel work, recovery options, and required decisions; no silent retry loop consumes the remaining budget.
- Every blockout cube or primitive has a stable `REPLACE`, `RETIRE`, or `RETAIN_INTERNAL_SKELETON` disposition linked to its plan and trace IDs; retained skeletons have an explicit non-visual support or collision duty and remain fully enclosed or non-rendering.
- `BLOCKOUT_CUBE_VISUAL_RETIREMENT=PASS` is recorded for the exact candidate before Stage 6. Runtime, fixed overview, reverse, contact, streaming, LOD or HLOD, visibility, and variant evidence contains no exposed cube face, production-finish material on a blockout primitive, seam, z-fighting, shadow, reflection, or silhouette contribution.
- Every asset demand traces to approved source-requirement and zone IDs and records role, priority, family completeness, variation, scale, contacts, reverse sides, visual and technical constraints, acceptance evidence, fallback, owner, and due stage.
- Project-native and ownership-confirmed library content was considered before new acquisition; discovery, entitlement, staging, representative approval, and production approval remain distinct; external purchases, downloads, installs, migrations, plugin enablement, and outsourcing have separate explicit authorization.
- `VISUAL_SLICE_READY` covers every asset family required by the declared slice, and `PRODUCTION_DRESSING_READY` covers every production-blocking demand with exact selected versions, license, compatibility, dependencies, cost, performance, cook, collaboration, replacement, and rollback evidence or an approved concept/scope waiver.
- After each composition-changing batch, same-condition reference/plan/prototype deviation records exist. Fixed overviews test assigned footprint, density, distribution, hierarchy, path, terrain, water, shade/void, and silhouette questions only; Stage 5-or-later runtime-rig evidence separately tests distance, enclosure, occlusion, reveal, route continuity, scale, and player readability.
- Gate approval is not based on aggregate Actor count: zone distribution, preserved shade and intentional voids, focal hierarchy, frontage and gaps, route continuity, and prohibited silhouettes each meet their own contract.
- Typology-critical areas pass their required sequence, hierarchy, negative-space, and silhouette rules; palace approval includes the gate -> outer court -> middle gate -> central courtyard -> main hall axis, and any fortress- or castle-like reading is a hard failure.
- AI workflow records identify the current stage, predecessor evidence, allowed mutations, promotion authority, and rollback target.
- Stable zone IDs, numeric review IDs, names, ASCII fallbacks, roles, anchors or bounds, semantic colors, marker Actors or debug-layer entries, and marker ownership are recorded before prototype geometry begins.
- Zone markers remain present and readable in overview and local evidence through the completed production-asset placement gate; any retirement has an explicit Stage 7-or-later cleanup record.
- The overview-camera set covers arrival, reverse, lateral, waterway/axis, elevation, and project-specific blind spots with the smallest sufficient number of cameras; no single hero overview or arbitrary fixed count substitutes for coverage.
- During Stages 2–4, overview evidence is the primary macro-composition diagnostic, every overview is labeled `DIAGNOSTIC_ONLY`, and auxiliary player-height/FOV proxies are limited to rejecting gross scale, width, slope, and occlusion failures without fine player-view composition.
- Stage 5 evidence records and uses the representative player controller and actual runtime camera rig, including project-relevant boom, offset, pitch, collision, and retraction behavior; Stage 6 and later player readability, asset density, and visual composition are judged through that rig.
- Overview evidence never approves player visibility, landmark readability, scale, or typology, regardless of stage.
- Every numbered stage and the route sub-gate has a recorded status; no downstream work is promoted from `PENDING_EVIDENCE`, `INVALID_EVIDENCE`, or an unrecorded gate.
- Combined stages are declared before mutation, and reopened stages preserve the accepted baseline and re-run dependent evidence.
- Functional audio and collision are tested early when they affect play, while final authoring and full audits are verified after integration.
- Streaming, persistence, warnings, and performance viability.
- World Partition is justified by the project scale, with documented streaming sources, grid/cell budgets, Data Layer ownership, HLOD intent, and teleport or fast-travel behavior.
- Representative streaming transitions, far-field views, loading recovery, and PCG-generated ownership are tested in the intended runtime configuration.
- Fixed-condition evidence before and after each major repair.

## Common mistakes

- Treating a POI as a prop or marker without a player question, action, consequence, or reward.
- Applying a 40-second rule as a uniform physical spacing requirement or filling every quiet area with low-value content.
- Testing only a whole-map traversal or a hero camera instead of the POI experience unit and its approach-to-payoff sequence.
- Confusing visual spectacle, traversal completion, or difficulty with the project's intended fun.
- Using arbitrary obstruction to create refusal without anticipation, player choice, or a worthwhile payoff.
- Using buildings, rocks, fog, or foliage to hide a flat spatial structure.
- Approving a route because its endpoints match terrain height, its AABBs do not overlap, or its debug visualization is visible.
- Adding routes after architecture is already treated as fixed, then moving unrelated props to hide a structural conflict.
- Treating a spline, semantic strip, or PCG exclusion mask as interchangeable with a complete playable route.
- Beginning rock and ground-cover generation without a `CONSIDERED` dependent-strata strategy decision, or treating the first available PCG graph as that decision.
- Building the first cube or placing broad asset batches before a versioned Area Composition Plan and its gate status are recorded.
- Installing or tuning blank-level lighting before the concept and floor plan are approved, then letting that implementation state drive or conceal unresolved spatial design.
- Automatically producing side/elevation profiles without first testing whether they retire a named vertical risk, or omitting them under `as appropriate` without a recorded sufficiency decision, user-facing explanation, and alternative-evidence mapping.
- Treating floor plan, node map, top-down, side profile, and elevation as mandatory separate files instead of review functions and conditional evidence within one versioned Area Composition Plan package.
- Treating Area Composition Plan `PASS` as permission to place prototype geometry before the Stage 2a source registry, quantitative zone contract, traceability map, tolerances, and explicit placement decision pass.
- Treating an approved floor plan as a loose visual suggestion, placing temporary blockout geometry freehand, or editing the plan afterward to legitimize drift instead of stopping placement and reopening Stage 2 or Stage 2a.
- Letting the builder self-approve blockout fidelity, advancing on relative improvement without an independent `PASS`, changing comparison cameras between retries, or hiding repeated failure until the time budget is exhausted.
- Keeping a blockout cube visibly exposed and assigning it a stone, plaster, metal, wood, terrain, or other production finish material instead of replacing or retiring it; a retained cube is an internal non-visual skeleton, not final art.
- Responding to non-converging blockout repairs by weakening the rubric or retrofitting the concept and floor plan, instead of separating implementation failure from a genuine `DESIGN_REVIEW_REQUIRED` source-design problem.
- Translating visual references by memory, silently averaging conflicting sources, or recording only qualitative phrases such as “dense” without a bounded target and measurement basis.
- Treating the concept as an object shopping list instead of extracting hero, structural, transition, contact, ordinary-repetition, gameplay, and atmosphere asset-family functions.
- Searching public listings before project-native and ownership-confirmed content, or reporting a listing, search hit, remembered purchase, or download option as proof of ownership.
- Treating `ASSET_PLAN_READY` as purchase or install authority, `VISUAL_SLICE_READY` as map-wide placement authority, or an acquired pack as production-approved without license, dependency, compatibility, integration, performance, and representative evidence.
- Approving a pack by advertised mesh count or hero screenshots while corners, caps, foundations, transitions, reverse sides, material control, contacts, and ordinary variation remain missing.
- Mapping only a folder or total Actor count while leaving arrays, proxy groups, paths, reserved voids, or Landscape changes without source-requirement trace IDs.
- Capturing a new convenient camera after a change, overwriting the previous comparison, or accepting an in-range total count while zone distribution, shade, hierarchy, frontage, or path continuity has drifted.
- Using one hero overview instead of a stable-ID set that covers arrival, reverse, lateral, waterway/axis, elevation, and identified spatial risks.
- Approving a palace from building size alone while its ceremonial axis or courtyard hierarchy is missing, or accepting a fortress- or castle-like silhouette.
- Using localized zone text without an always-visible numeric ID and ASCII fallback, allowing missing glyphs or clipping to erase the area's identity.
- Using a high overview camera to approve player visibility, typology, landmark readability, or scale instead of the actual player tracking-camera height and FOV.
- Precisely tuning player-view composition or detail during Stages 2–4 to a static height/FOV proxy, or treating that proxy as proof of boom, shoulder offset, pitch, SpringArm collision, or retraction behavior.
- Reaching Stage 5 without the actual runtime camera rig, or judging Golden/Visual Feasibility Slice readability, asset density, or visual composition from a fixed proxy instead of that rig.
- Applying broad Landscape terrain before the Terrain Representation Review when the target version and project configuration support Mesh Terrain, or replacing the selected representation without recording the comparison, recommendation, owner, fallback, and rollback. A flat cube or plane still defers the highest-risk spatial assumptions until production.
- Relying on visual memory, Outliner browsing, or production art alone to identify zones, or deleting zone markers as part of proxy replacement before the asset-placement gate passes.
- Treating concept art as a complete level specification or treating user approval as a substitute for runtime evidence.
- Choosing a concept that available assets cannot support.
- Scaling a weak representative slice.
- Waiting until the end to discover that audio, collision, lighting, or streaming changes the player experience.
- Letting an AI agent begin a downstream level stage because a Tool call succeeded, a screenshot looks convincing, or the agent feels confident.
- Treating a small-level combined pass as permission to omit a stage's decision question, evidence, approval, or rollback target.
- Enabling World Partition because a template exposes it, without defining cell budgets, ownership, streaming sources, or a recovery plan.
- Treating a fully loaded editor view as evidence that a partitioned world works at runtime.
- Deleting visually appropriate content instead of repairing collision.
- Equating Actor count or grounded ratio with visual quality.

## Research basis and further reading

These sources support the durable principles above without implying that one studio's exact sequence is universal:

- [Epic Games: Project Setup and Level Blockout](https://dev.epicgames.com/documentation/en-us/unreal-engine/designer-01-project-setup-and-level-blockout-in-unreal-engine) — sketching, node maps, scale, blockout, sightlines, and early runtime testing.
- [Epic Games: World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine?lang=en-US) — streaming sources, actor loading policy, HLOD, and large-world data management.
- [Epic Games: World Partition - Data Layers](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition---data-layers-in-unreal-engine?lang=en-US) — editor organization, runtime state, and Data Layer ownership.
- [Epic Games: Mesh Terrain](https://dev.epicgames.com/documentation/unreal-engine/mesh-terrain-in-unreal-engine) — the version-sensitive Mesh Terrain representation, its Experimental status, and support for terrain relationships that a heightfield cannot express; verify the target build.
- [Epic Games: Crafting Mesh Terrain](https://dev.epicgames.com/documentation/en-us/unreal-engine/crafting-mesh-terrain-in-unreal-engine?application_version=5.9) — World Partition, terrain scale, modifiers, priority, and production-context prerequisites; use it to inform the comparison, not as an editor procedure here.
- [Epic Games: Level Design Content Examples](https://dev.epicgames.com/documentation/en-us/unreal-engine/level-design-content-examples?application_version=4.27) — an illustrative Prototype → Meshing → Lighting → Polish progression.
- [GDC Vault: Invisible Intuition — Blockmesh and Lighting Tips](https://www.gdcvault.com/play/1025179/Level-Design-Workshop-Invisible-Intuition) — blockmesh, player guidance, lighting, and early playtest reasoning from Naughty Dog and NYU Game Center contributors.
- [The Level Design Book: Blockout](https://book.leveldesignbook.com/process/blockout) and [Playtesting](https://book.leveldesignbook.com/process/blockout/playtesting) — massing, metrics, wayfinding, playable blockouts, and testing as the design experiment.
- [GDC: The Vertical Slice](https://media.gdcvault.com/gdc2015/presentations/Donovan_Greg_TheVerticalSlice.pdf) — a representative cross-section used to prove the intended player experience before production scale.
- [Ubisoft Toronto NEXT: Level Design Brief](https://static-wordpressv2.ubisoft.com/toronto.ubisoft.com/wp-content/uploads/2024/09/Ubisoft-Toronto-NEXT-2024-2025-Level-Design-Brief-1.pdf) — a concrete public example of a mission design document progressing to a playable blockout with feedback between phases.
- [Ubisoft Reflections: Ode behind the scenes](https://news.ubisoft.com/en-us/article/4XfuzwMvLzoWREf81P74Tn/ode-behind-the-scenes-of-reflections-musical-exploration-game) — an example of flow and navigation being established before musical patterns are layered into the world, while audio and visuals remain interdependent.

## Research notes on experience density

The following sources inform the experience-design additions without implying that one studio's exact rule is universal:

- [NDC25: 오픈 월드 레벨 디자인 시작하기](https://www.youtube.com/watch?v=Am3UnsgZqgo) — the presentation that motivated the explicit treatment of experience density, POI hierarchy, and refusal/reward in this chapter.
- [매경 게임진: 좋은 오픈월드 설계와 40초 규칙](https://game.mk.co.kr/news/it/11353182) — a public report describing POI purpose, large/medium/small hierarchy, the 40-second heuristic, and reveal/occlusion patterns; use the heuristic as a calibrated hypothesis rather than a law.
- [공개 발표 정리: 오픈 월드 레벨 디자인](https://mongmyo.tistory.com/49?category=1248586) — a secondary summary useful for the POI-unit and tension-curve interpretation, not a replacement for the primary presentation.

## Related topics

Development Process; Content & Asset Architecture; Procedural Systems & PCG; Rendering; Performance & Scalability; Validation, Testing & Debugging; Production Pipeline; Team Collaboration & Source Control; AI-Assisted Development.
