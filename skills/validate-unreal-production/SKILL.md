---
name: validate-unreal-production
description: Define, execute conceptually, or review Unreal production validation across rendering, performance, testing, debugging, content flow, builds, cooking, packaging, release readiness, collaboration, source control, recovery, and rollback. Use when setting success criteria, quality gates, evidence, budgets, test layers, or a definition of done. Do not use as a substitute for the tools that run tests or mutate the Editor.
---

# Validate Unreal Production

Define success before implementation and judge the final outcome against evidence rather than effort or command success.

## First priority: contextual judgment from cases

Apply the [first Handbook principle](../reason-about-unreal-development/references/00-philosophy.md#learn-judgment-from-cases-first) before selecting implementation or adding procedure. Start with the relevant chapter's decision contrast and, when useful, a retained evidence-backed case. Focus on the disputed outcome and the evidence capable of establishing it. Explain the mechanism that transfers, a context difference that could change the choice, and the smallest discriminating test.

Keep this reasoning in the existing brief or review record. Do not add a new gate, mandatory literature search, or form to a routine task. Constructed teaching scenarios are not production evidence; existing source, safety, authorization, and promotion requirements remain in force. If a local repair cannot address the observed failure, reopen the diagnosis at the appropriate scale.

## Load only the relevant Handbook chapters

- Read [12-validation-testing-debugging.md](references/12-validation-testing-debugging.md) for every validation or production-readiness request.
- Also read [10-rendering.md](references/10-rendering.md) for visual goals, materials, lighting, atmosphere, or rendered evidence.
- Also read [11-performance-scalability.md](references/11-performance-scalability.md) for budgets, profiling, streaming, memory, frame time, load, or scalability.
- Also read [13-production-pipeline.md](references/13-production-pipeline.md) for builds, cooking, packaging, deployment, distribution, or operational recovery.
- Also read [14-team-collaboration-source-control.md](references/14-team-collaboration-source-control.md) for ownership, review, integration, handoff, asset conflicts, or source control.
- For a study of how readers apply the handbook, use the [judgment exercises and assessment guide](references/judgment-evaluation.md) or its [Korean edition](references/judgment-evaluation.ko.md).
- When the claim depends on terrain, water or a crossing, use the affected [environment section](../design-unreal-worlds-and-levels/references/environment-design.ko.md) for a discriminating route. The [StormSea comparison](../analyze-unreal-development-cases/references/stormsea.ko.md#cost) illustrates why a matched view, runtime contact and frame cost require different evidence.
- For UE 5.9 adoption, use the [release review](references/13-production-pipeline.md#ue-59-release) or [Korean edition](references/ue-5-9-release.ko.md). Match the build, operation and target to the claim. Use the [Preview record](references/ue-5-9-preview.ko.md) for historical comparisons.

## Prepare Korean user-review versions

For every artifact the user must inspect, approve, or retain as a decision record, deliver a clearly paired Korean-language version as a separate artifact whenever the original is not Korean. Apply this to concept images, floor plans and layout drawings, annotated diagrams, specifications, checklists, review reports, handoff documents, and comparable records. Preserve both versions, use paired identifiers or filenames, and keep decision-bearing content equivalent.

Localize decision-bearing visual text such as labels, annotations, legends, captions, and callouts inside the Korean copy. For a text-free visual, provide a separate Korean review sheet containing the visual, Korean title and caption, review criteria, and decision notes. Do not mark the handoff complete until the Korean version is reviewable; disclose any element that cannot be translated or reproduced faithfully.

## Build the validation system

1. Translate intent and requirements into observable success criteria.
2. Classify checks as experience, functional, visual, performance, compatibility, persistence, collaboration, delivery, or recovery evidence.
3. Define the required environment, configuration, platform, data, and comparison baseline.
4. Separate hard failures from scored qualities and acceptable warnings.
5. Assign authority for producing evidence, reviewing it, approving promotion, and initiating rollback.
6. Establish gate states that distinguish pass, fail, pending evidence, and invalid evidence.

For a declared `BOUNDED_PROTO_EDIT` on an already accepted prototype, define a compact `operation_verdict` over the explicit target set, protected-scope snapshot, target-specific transform/grounding postcondition, and saved persistence. Keep `promotion_verdict` separate and unchanged: full visual review, PIE, independent review, broad Area Composition Plan/translation re-check, and fixed-camera evidence may be `NOT_RUN_BY_CONTRACT`, not an accidental pass. Direct Landscape, water, bridge, zone-marker, route/navigation, streaming, camera, or playable-composition changes reopen the normal validation gates; the fast path is a scope-risk reduction, not removal of safety. Before broad terrain mutation, require Chapter 04's Terrain Representation Review when the target context supports Mesh Terrain; do not treat feature support as a selection decision, and preserve the comparison, user/designated-approver decision, fallback, and rollback evidence.

## Cover the production lifecycle

Include relevant layers:

- static and structural checks;
- compile, asset, and automation tests;
- PIE or runtime scenarios;
- rendering and fixed-condition visual evidence;
- CPU, GPU, memory, streaming, load, and scalability budgets;
- cook, package, deployment, and clean-environment checks;
- source-control recovery and integration checks;
- representative edge cases and failure recovery.

For level work, validate the fun thesis and at least one POI or encounter unit alongside spatial, runtime, visual, performance, and delivery evidence. Treat experience density, tension and release, player choice, and payoff as design-specific criteria; do not replace them with a universal score or a fixed spacing rule.

Validate Stage 2 as one versioned Area Composition Plan package, not as a mandatory file count. Floor-plan/footprint, node/connectivity, annotated top-down, and any conditionally required side/elevation components may be integrated or separately linked when each remains identifiable and reviewable. Once the plan-view evidence is inspectable and before profile production or package-scope finalization, require a `vertical_information_assessment` covering terrain relief, multi-level circulation, cliffs/overhangs/tunnels/bridges, sightline occlusion, and architecture-terrain vertical relationships, plus evidence that its result and basis were communicated to the user or designated approver. Accept `INSUFFICIENT` only when the named side/elevation profiles are present and scoped; accept `SUFFICIENT` only with an omission reason and an alternative-evidence mapping for every applicable risk; reject `PENDING_EVIDENCE` or an unrecorded decision. This assessment does not satisfy Chapter 04's Terrain Representation Review or select Landscape versus Mesh Terrain.

Before accepting level prototype evidence, require both a recorded Area Composition Plan and a `PASS`ed Stage 2a Reference-to-Prototype Translation Contract before the first content-bearing geometry mutation. The plan must define a stable-ID set of fixed overview cameras whose risk-based coverage includes arrival, reverse, lateral, waterway/axis, elevation, and project-specific relationships; a single hero overview or an arbitrary fixed count is insufficient. Use the world-design Skill's [schema](../design-unreal-worlds-and-levels/references/reference-to-prototype-translation.schema.json) and [template](../design-unreal-worlds-and-levels/references/reference-to-prototype-translation.template.json), or a documented equivalent. The translation contract must inventory source authority, define zone-level quantitative composition ranges and hard failures, trace every planned and realized proxy group, path, water or bridge feature, reserved void, and terrain change to a source requirement, and preserve same-condition deviation evidence. Treat every fixed overview as `DIAGNOSTIC_ONLY`: it may approve assigned macro metrics such as zone distribution, footprint, density, hierarchy, paths, terrain, water, shade or void preservation, and silhouette, but never player visibility, scale, readability, or typology. During Stages 2–4, allow recorded player-height/FOV proxies only to reject gross scale, width, slope, or occlusion failures. Require the actual runtime camera rig at Stage 5 Playable Blockout, and use it for distance, enclosure, occlusion, route continuity, readability, asset density, and player-facing visual composition from the Visual Feasibility Slice onward.

Before accepting concept-led asset work, require the Content & Asset Architecture Skill's [Concept-to-Asset Readiness schema](../design-unreal-content-architecture/references/concept-to-asset-readiness.schema.json) and [template](../design-unreal-content-architecture/references/concept-to-asset-readiness.template.json), or a documented equivalent. Require `ASSET_PLAN_READY` before the Experience Prototype, `VISUAL_SLICE_READY` before Stage 6, and `PRODUCTION_DRESSING_READY` before Stage 7. Verify that demands trace to approved source requirements and zones; project-native and ownership-confirmed inventory was considered before new acquisition; selected versions have explicit entitlement or provenance, acquisition authority, license, compatibility, dependencies, total integration cost, representative evidence, and rollback; and every production-blocking demand is production-ready or has an approved concept/scope waiver. Treat search, ownership, download, staging, representative approval, and production approval as different evidence states. No design gate authorizes an external transaction or Editor mutation by itself.

## Preserve evidence integrity

Do not let the builder silently lower the acceptance bar. Keep failed and superseded results, compare from equivalent conditions, and require independent read-only review when the risk or policy warrants it. Reject aggregate Actor-count parity as sufficient reference-to-prototype evidence: zone distribution, footprint and density, preserved shade and intentional voids, hierarchy, frontage and gaps, route continuity, water and bridge relationships, and prohibited silhouettes retain separate verdicts. A focused repair pass closes only its named target; it does not imply full production acceptance.

Report the evidence, blockers, weakest system, next corrective action, regression risk, and truthful gate state. Leave concrete test commands, profiler operation, captures, packaging, and Editor mutation to the appropriate execution skill.
