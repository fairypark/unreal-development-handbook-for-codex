# 09 — Procedural Systems & PCG

## Purpose

Encode repeatable spatial or content logic while preserving determinism, authorial control, performance budgets, and evidence-based validation.

## Decision contrast: Distribution must express a relationship

**Evidence class:** constructed teaching scenario; no measured production outcome is claimed.

**Situation.** Two procedural passes place the same number of objects: a uniform scatter across a region and a distribution shaped by substrate, paths, exclusions, and authored landmarks.

**Choice and reason.** When the concept depends on ecological or spatial continuity, compare the second distribution because it encodes why objects occur together and why some ground stays open. Share the necessary spatial authority without forcing every consumer to use an identical response.

**When the choice changes.** A uniform field can be suitable for a sampling test or an intentionally regular cultivated system. Shared data cannot repair a source whose visible shape is unsuitable, and determinism alone does not make a distribution convincing.

**Smallest useful test.** Hold seed, source, and view conditions stable while testing distribution. Inspect transitions, negative space, reverse views, and the ordinary repetition that appears after expansion.

## Intent

The retained [meadow distribution case](../../analyze-unreal-development-cases/references/16-case-studies.md#case-recovering-a-meadow-through-source-capability-and-coupled-ground-cover) connects substrate and placement, then records repetition after expansion. Several inputs changed across the recovery, so it supports scoped lessons and further tests rather than isolating one generator as the cause or prescribing one parameter set.

Use procedural systems to scale a proven rule, not to compensate for unsuitable source content, unclear composition, or missing ownership.

## When to use

Use procedural generation for repeatable distribution, density gradients, ecological or construction rules, exclusions, large-area regeneration, and controlled variation. Prefer direct authorship for hero composition, unique transitions, narrative specificity, and exceptions whose value comes from intentional placement.

## Design workflow

1. Define the visible or gameplay responsibility and approved scope.
2. Inspect source assets at final material, scale range, and viewing distance.
3. Author one coherent source assembly before proceduralizing multi-part relationships.
4. Assign semantic roots and required, optional, collision, and helper roles.
5. Preserve hierarchy and remove dependent children when required parents fail.
6. Separate generators by responsibility and use one orchestration authority for exclusions and final composition.
7. Expose deterministic seeds, masks, density, scale, slope, height, distance, and platform constraints.
8. Validate the isolated pattern, contact, unchanged scene context, and final role before broad promotion.

### Reuse a proved relationship, not a fixture configuration

A small procedural learning fixture can prove a relationship before suitable
production assets exist: parent changes propagate to descendants, filtering a
required parent removes its children, an explicitly declared local axis aims at
a target, or several support samples reject a placement that its center accepts.
The [retained PCG diagnostic case](../../analyze-unreal-development-cases/references/16-case-studies.md#case-an-inspectable-pcg-learning-fixture-is-not-a-production-starter)
records such results and a failed visual explanation repaired under unchanged
comparison cameras. It does not prove that the assembly, scene, or runtime mode
is ready for a different environment.

For a new candidate, keep the relationship and replace its context: semantic
root and parent keys, coordinate frame and mesh axis, final transformed
footprint, query-source authority, thresholds with units, and expected failure
behavior. Use the smallest parameter change or negative control that could
disprove that relationship. A center hit with a missing corner is useful as a
deliberate counterexample, but its failure meaning must be legible in the view
used to teach or accept the comparison. A smaller sampling distance can miss
a discontinuity; more permissive thresholds can admit it. Neither is a repair
unless that change matches the new support responsibility.

Inspect the consumer as well as its configuration. Correct point counts and
descriptor values do not establish actual world transforms, effective
collision, materials, or current source hits. If a query returns points with
invalid hit state, inspect its semantics and source filtering before changing
terrain. If output differs from the descriptor, distinguish the current
generated resource from the intended configuration before blaming lighting or
establishing a universal cache workaround. Treat engine-specific fixes as
version-bounded observations, not copied defaults.

### Procedural artifact lifetime and authorship mode

Choose the lifetime and authority of the result before choosing the graph,
node, or execution technology. This decision is independent from World
Partition and runtime generation modes:

| Authorship mode | Appropriate use | Required production contract |
| --- | --- | --- |
| Persistent parametric system | The result must be regenerated, tuned, inspected, shared, or updated when source data changes. | Preserve the rule asset, input and dependency versions, parameters, output ownership, regeneration trigger, save/source-control policy, override policy, and rollback path. |
| Instant one-off generation | A bounded result is useful, but retaining a reusable graph would add no meaningful future control. | Record the request and source identity, exact generated outputs, owner, validation, persistence, cleanup, rollback, and the condition that would require promotion to a persistent system. |
| Direct authored content | A unique focal result depends on deliberate human authorship more than repeatable generation. | Preserve authored ownership, dependencies, validation, and change history; do not present the result as reproducible automation. |

Instant does not mean disposable, stateless, or automatically safe. Once a
one-off result is saved, referenced, streamed, reviewed, or manually corrected,
its ownership and recovery obligations are equivalent to other project
content. If the team later needs parameter changes, regeneration, repeated use,
or consistent variation, reclassify it as a persistent system rather than
replaying an undocumented one-off operation. Direct authorship is preferable
when the desired composition is singular and the cost of encoding a reusable
rule exceeds its expected reuse.

### AI-assisted spatial uncertainty

AI-assisted placement and generation amplify familiar spatial errors; they do
not create a new category of geometric truth. Before scaling, classify and test
the representative batch for:

- pivot or origin assumptions;
- local-axis and orientation conventions;
- final transformed mesh bounds rather than Actor centers;
- overlap and minimum separation;
- terrain contact and multi-point grounding;
- gameplay, navigation, camera, and maintenance clearance.

Use the final generated identity, transform, asset bounds, contact samples, and
clearance envelope as structural evidence. A plausible screenshot, point
count, or successful graph call cannot prove occluded overlap, back-side
contact, collision, navigation, save persistence, or regeneration safety. If a
person rotates, moves, deletes, or replaces an AI-generated result, record the
change as an approved authored exception or a cause-level correction to the
generator. Manual repair is valuable design input, not retrospective evidence
that the original generation passed.

### Spatial authority and route-coupled generation

When a generator depends on circulation, boundaries, or buildable space, identify the authoritative spatial source before generating content. A route graph or spline may drive review geometry, playable-surface planning, and exclusion masks, but those outputs remain separate responsibilities with separate validation. Do not let a debug line, semantic strip, or exclusion mask stand in for a complete traversable route.

Derive route-related masks from the same versioned source used by corridor validation. Record the width, clearance envelope, surface provider, branch identity, and lifecycle state that the generator consumed. Regenerate after a route or terrain change, then recheck both the route and every generator that depends on its mask. If a route is still exploratory, keep generated ecology and construction candidates clearly unapproved rather than allowing them to become hidden blockers.

## Generation modes and the World Partition contract

Choose a PCG generation mode from the content scale, ownership, streaming behavior, and time-to-screen requirement. The modes are different production contracts, not interchangeable switches:

| Mode | Appropriate use | Main risk to validate |
| --- | --- | --- |
| Non-partitioned | Small, local, or intentionally atomic results where simple ownership is more valuable than streaming granularity. | A large domain creates an unstreamable or expensive result. |
| Partitioned | Large static or baked results that should be divided across a predictable grid and streamed with the world. | Grid size, cell ownership, regeneration scope, and cross-cell continuity are wrong. |
| Hierarchical | Content with meaningful scales, such as large rocks or trees at coarse grids and ground cover at finer grids. | A single grid causes poor streaming, excessive work, or visible scale transitions. |
| Runtime | Content that must generate and clean up near an active source during play, PIE, or standalone execution. | Generation scheduling, cleanup, pooling, cache use, or time-to-screen causes hitches or visible popping. |

For partitioned or hierarchical generation, choose grid sizes from the generated asset footprint and streaming budget. Larger, less numerous meshes generally belong to larger grids; smaller, more numerous detail can use smaller grids. Do not infer that deterministic inputs guarantee deterministic arrival order when runtime work is scheduled in parallel. If order affects composition, gameplay, or evidence capture, make the dependency explicit or remove the order dependency.

Treat Data Layer and HLOD assignment as part of the output contract. Each spawn or target branch should define whether generated actors inherit the source layer, use a referenced layer, or intentionally remain outside runtime layer changes. The same decision applies to HLOD ownership. A graph is not production-ready if it produces the right count of actors but loses the world's streaming, visibility, or review boundaries.

Runtime generation also needs a source and cleanup policy: identify which players, editor views, World Partition sources, or explicit components can trigger generation; define increasing generation radii by grid scale; set a cleanup radius that prevents thrashing; and measure scheduler work, pooling, cache use, and frame-time contribution under movement and teleportation. Validate the transitions, not only the final generated image.

### Bidirectional terrain and PCG data flow

When a procedural system both reads terrain or partition data and writes a
terrain or mesh result back into that same world, treat the relationship as a
versioned data-flow contract rather than as a convenient graph connection. The
terrain source, the query/read layer, the generated or modified write layer,
and the published result must each have an owner, identity, precedence, and
validation responsibility.

Define the generation boundary explicitly:

1. capture an immutable source snapshot or declared source revision;
2. query only the approved source layer and record its revision, priority, and
   sub-priority where those affect the result; keep the declared query/write
   priority pair aligned unless an iteration contract explicitly says why it
   differs;
3. generate or modify a separate write layer while preserving original source
   positions or equivalent immutable source attributes when point or element
   correspondence affects the write;
4. publish the result only after checking topology, bounds, collision,
   navigation, material, and partition contracts;
5. make the next run consume the declared published revision, not an
   accidentally self-inclusive intermediate result.

Do not let a write layer become the query source for the same generation
without an explicit iteration contract. A query that includes its own writes
can create a feedback loop, drift on every regeneration, duplicate changes, or
make a successful graph execution look correct while the result is not
idempotent. If iterative refinement is intentional, record the iteration
limit, convergence or stopping test, source revision, precedence rules, and
rollback to the last accepted revision. Otherwise fail closed when layer
authority, priority, source identity, or mapping is ambiguous.

For terrain and mesh-terrain workflows, validate repeated generation from the
same snapshot, cross-partition seams, save/reopen persistence, packaged or
runtime parity, PCG consumer behavior, performance and memory, and recovery
after a partial write. Reopen the contract when terrain topology, modifier or
graph version, priority ordering, partition layout, target platform, or
fallback changes. The graph's success state is execution evidence only; it is
not proof that the world state is correct or safe to promote.

### Dependent-strata strategy gate

When a placement request contains a source stratum and a dependent stratum—for example, rocks or stone hardscape followed by grass or other ground cover—run this conditional sub-gate of Stage 2a before the first content-bearing generator, Foliage, or batch-placement mutation. The gate is required even when the final choice is manual placement. Its purpose is to prove that the AI considered the video-style distance/exclusion method and selected a method for stated spatial reasons rather than inheriting an implementation from a tutorial or from the first tool that happens to be available.

Always record the following in the workflow or translation contract:

- `applicability`: `APPLICABLE` or `NOT_APPLICABLE`;
- `consideration_status`: `CONSIDERED`;
- `selected_mode`: `VIDEO_DISTANCE_EXCLUSION`, `MASK_OTHER`, `DIRECT_AUTHORED`, or `PENDING_EVIDENCE`;
- the decision reason, source authority, dependency order, units, clearance, transition band, validation method, and gate status;
- the source mesh or footprint version, generation/graph version, target platform, and evidence IDs when the mode is applicable.

Use the following decision order:

1. Select `VIDEO_DISTANCE_EXCLUSION` when the hardscape output has a stable final footprint or a declared conservative footprint, the dependent layer should clear or approach that footprint, and the project can validate final transformed mesh separation. Generate the source first, publish its footprint, then derive the dependent candidates and inner exclusion or outer transition band from that authority.
2. Select `MASK_OTHER` when a route, Landscape region, volume, Data Layer, or another spatial rule is the real authority and a hardscape-distance relationship would be misleading or redundant. Record why that authority owns the exclusion.
3. Select `DIRECT_AUTHORED` when the source is exploratory, hero-specific, irregular in a way that the declared bounds cannot represent, or intentionally composed by hand. Keep any procedural broad layer separate from the authored exception and record its provenance.
4. Select `PENDING_EVIDENCE` when source bounds, scale, units, ownership, engine support, target-platform budget, or the intended contact relationship is unresolved. Keep dependent placement read-only until the missing evidence is resolved.

`CONSIDERED` is not the same as `VIDEO_DISTANCE_EXCLUSION`: the record must preserve the rejected alternatives and the reason for the final selection. A `PASS` strategy gate authorizes only the selected responsibility; it does not approve visual quality or map-wide duplication. Reopen it when the source mesh, footprint, transforms, graph version, generation mode, terrain, exclusion rule, or target platform changes.

### Hardscape-to-ground-cover exclusion

A common multi-stratum pattern is to generate a hardscape assembly such as stone tiles, rocks, a curb, or a constructed edge, then generate ground cover in the remaining surface and in a controlled contact or transition band. This is a spatial dependency contract, not a universal graph recipe.

Use this pattern when the source assembly has a stable spatial footprint and the dependent layer must remain clear of, or intentionally approach, that footprint. Prefer direct authorship or a different mask when the source is still exploratory, its bounds are not trustworthy, or the visual result depends on hero-specific placement.

Design the contract as follows:

1. Author and validate the hardscape assembly first. Give it a semantic root and one published output that downstream generators can consume.
2. Treat the final hardscape footprint as the exclusion authority. Use conservative transformed bounds or another declared spatial representation; center-to-center distance alone can under-exclude large, rotated, or irregular meshes.
3. Generate ground-cover candidates from the authoritative terrain or surface provider, then calculate the nearest source distance. A distance operation such as a PCG Distance node may provide the attribute, but the durable contract is the declared footprint and its validation, not a particular node. Convert that distance into an inner exclusion radius and, when useful, an outer transition band whose density or scale changes gradually.
4. Keep the exclusion and final composition in one orchestrator. A missing, stale, or failed hardscape source should fail closed or remain visibly unapproved rather than silently allowing a second generator to fill the gap.
5. Expose the clearance, transition width, sample spacing, density, variation, seed, source/target representation, and platform constraints. Record units and do not promote a tutorial's numeric default across different asset scales.
6. Recompute and validate the minimum source-to-target separation after final translation, rotation, scale, projection, and mesh selection. A point attribute or center sample is diagnostic; it is not proof that the rendered mesh clears the hardscape.
7. Reopen validation when the source mesh, source bounds, transforms, graph version, terrain, exclusion rule, or generation mode changes.

The trade-off is between cost and fidelity. Conservative bounds are cheap and safe but can create gaps that are wider than the art direction intends. More precise mesh or distance-field representations can improve contact bands but add authoring, memory, or generation cost. Choose the representation from the visual and collision responsibility, then measure the result at representative scale and viewing distance.

### Version-sensitive rendering and culling decisions

Nanite detail streaming, PCG generation, traditional distance culling, and HLOD solve different problems. Do not treat enabling Nanite as evidence that a distance-cull policy is active, or treat a low visible instance count as proof that generation and memory cost are acceptable.

For any version-sensitive rendering or visibility feature, record the engine build, target hardware, feature maturity, prerequisites, fallback and evidence date. When a distance cutoff matters, test the chosen representation or generation policy on the shipping target.

For broad PCG coverage, choose non-partitioned, partitioned, hierarchical, or runtime generation from ownership and time-to-screen requirements. Validate grid ownership, source and cleanup radii, Data Layer and HLOD behavior, scheduler work, and transitions while moving or teleporting. The choice is a production contract, not a post-hoc optimization toggle.

**UE 5.9 forest comparison.** Epic describes faster Nanite cluster culling and still lists view-specific distance culling as unsupported. If the complaint is a dense horizon, inspect the visible transition on a repeatable route. If it is memory, count generated instances and measure residency. If it is GPU cost, compare the relevant passes with repeatable controls. The [Preview forest runs](../../validate-unreal-production/references/13-production-pipeline.md#ue-59-megajam-preview) had equal instance counts and inconsistent control timings. They cannot predict a frame-time gain on the release build. [Release notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes) · [Nanite rendering limitations](https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine#rendering)

PCG Paint has a separate authoring risk. Epic recorded delayed updates after a paint stroke in 5.8.4 (UE-401568). On the target build, compare brush input and generated output after one stroke without further edits, then regenerate and reopen. In the UE5_9 Preview fixture, one Place Tool stroke on a Mesh Partition increased the tree instance count from one to two by 0.281 s without further editing input. At 0.015 s only the brush points had increased. Both positions matched after regeneration and a fresh process reopened the map. The timing is an observation for that brush, graph and mesh. Use completion and instance positions to judge the release build. A fixed delay can hide a failure. [Project run and limits](../../validate-unreal-production/references/13-production-pipeline.md#ue-59-megajam-preview) [5.8.4 issue report](https://forums.unrealengine.com/t/5-8-4-hotfix-released/2842775)

## Ecology and placement

Build canopy, understory, shrubs, ground cover, deadfall, and contact debris as distinct strata. Use gradients, clusters, transitions, and intentional gaps rather than uniform scatter or perimeter rings. Validate broad assets across their visual footprint; a center hit or grounded point count does not prove believable support.

### Couple substrate and vegetation through shared spatial data

Ask how quickly each input changes. In a [wetland](../../design-unreal-worlds-and-levels/references/living-landscapes.ko.md#wetlands), seasonal flooding may explain where reeds grow while today's water depth decides whether a crossing is open. Regenerating both on each wave can move established cover and invalidate a route. Check the same bank at two water levels and after a cell reload.

When the intended environment requires visible continuity between ground cover and its substrate, give material coverage and placement a common, versioned spatial authority. A colony field can drive both placement probability and the grass-to-bare-ground blend through different response curves. Shared authority does not require identical masks or a plant at every green pixel. Intentional bare ground, shade, moisture, and authored exceptions remain part of the design.

Record the coordinate frame, units, origin policy, extent, seed or immutable samples, field version, authored accents, consumer mappings, and regeneration dependencies. Route, water, and hardscape exclusions retain their own declared authority and precedence; a habitat field cannot override traversal clearance. Validate open intervals, colony edges, terrain contacts, and ordinary repetition alongside the focal view.

Equivalent formulas in different execution paths do not establish equivalent output. Sampling, floating-point precision, coordinate transforms, and texture addressing can make an offline placement field differ from its rendered material. Compare samples at shared positions, including negative coordinates and cell boundaries, under a predeclared tolerance. Prefer shared immutable field data when separate implementations cannot demonstrate agreement. Keep numerical parity, visible continuity, and final visual approval as distinct results.

Use this coupling only where it serves the concept. Authored gardens, stylized surfaces, seasonal transitions, or intentionally sparse vegetation may require different relationships. Reuse the data contract and validation method; retune the field, mix, scale, and material values in the new context.

## Comparative iteration

Expose one candidate at a time. Disable superseded generations and verify which components contribute to the frame before comparison. Overlapping candidates invalidate the result even when every graph reports success.

## Procedural exceptions and override provenance

Keep the procedural base and manual exceptions as separate layers with one declared authority. Use an exception for a focal composition, sightline, traversal requirement, story beat, ecological transition, or other approved design intent—not to hide a broken rule or an unvalidated source asset.

UE 5.8's PCG Manual Edit and Data Override System are a version-specific implementation of this contract: they allow selected generated data to be excluded or modified non-destructively and restored while exposing applied overrides for inspection. Treat these changes as a delta layer over a versioned procedural base, not as a replacement source of truth. Before promotion, record the generating graph and input snapshot, stable target identity or mapping policy, scope, intent, owner, approval, and rollback or revalidation condition. During regeneration, reapply an override only when the base remains compatible; classify missing or ambiguous mappings as orphaned or conflicting rather than silently baking, erasing, or duplicating them. Because the UE 5.8 Data Override System and PCG Editor Mode are version-sensitive and Experimental, validate persistence, regeneration, source-control behavior, performance, and fallback under the project's target build before making them a production dependency.

For every accepted exception, record the source generation identity, seed or input snapshot, graph version, target scope, intent, owner, approval, priority, expiration or revalidation condition, and rollback action. A manual change that cannot be traced back to the generated baseline is a future regeneration failure waiting to happen.

Regeneration must preserve valid overrides, report orphaned or conflicting overrides, and never silently erase or duplicate them. A graph change, asset replacement, World Partition change, or changed exclusion rule reopens validation for affected exceptions. Keep temporary exploration visibly distinct from a promoted exception, and review exceptions as a growing maintenance budget rather than allowing them to become a second hidden generator.

| Layer | Responsibility | Failure if missing |
| --- | --- | --- |
| Procedural base | Repeatable rule, broad coverage, deterministic inputs, and regeneration. | Manual edits become the only undocumented source of truth. |
| Exception record | Intentional deviation, owner, scope, provenance, precedence, and revalidation condition. | Regeneration silently breaks composition or gameplay. |
| Promotion and rollback | Decide when an exception is accepted, how it is compared, and how it is removed. | Temporary experiments accumulate as permanent technical debt. |

## Validation checklist

- Deterministic regeneration under recorded inputs.
- Clear responsibility, hierarchy, exclusions, and ownership.
- Artifact lifetime and authorship mode are declared, with output ownership, persistence, cleanup, rollback, and reclassification conditions.
- AI-assisted spatial batches verify pivot, orientation, final transformed bounds, overlap, grounding, and clearance on a representative sample before scaling.
- Bidirectional terrain/PCG flows have an immutable source revision, separate query and write layers, explicit priority or sub-priority, feedback-loop protection, and a published-result validation boundary.
- For dependent strata, the source footprint authority, clearance or transition band, units, dependency order, and stale-source behavior are recorded.
- A single declared spatial authority for route-coupled masks, with route version, width or clearance inputs, branch ownership, and regeneration dependencies recorded.
- Counts, coverage, contact, minimum separation after final transforms, collision, navigation, warnings, and regeneration time.
- Instancing, LOD or Nanite, HLOD, streaming, memory, and frame-budget viability.
- Version-sensitive culling or rendering claims include engine identity, target platform, fallback, and direct visibility/performance evidence.
- Generation mode, partition grid, Data Layer and HLOD ownership, source radii, cleanup behavior, scheduler limits, and cache or pooling behavior are documented.
- Procedural output and manual overrides are separate, with precedence and ownership documented.
- Each promoted override has scope, intent, source generation identity, graph version, approval, and rollback or revalidation conditions.
- Regeneration detects orphaned or conflicting overrides and preserves accepted exceptions without silently duplicating them.
- Runtime generation is tested while moving, stopping, turning, and teleporting, including time-to-screen, cleanup, popping, and recovery after a failed or interrupted generation.
- Player-height, reverse, elevated, and contact evidence as appropriate.
- No visible tiling, equal spacing, repeated hero assemblies, or impossible ecological placement.
- No generated result is evaluated as a route, playable surface, or approval evidence unless that responsibility was explicitly implemented and validated.
- Active, unapproved, hidden-recoverable, and retired outputs are reported separately during comparison and blocker audits.
- Revalidation after reuse in a new context.

## Common mistakes

- Baking manual changes into generated output and losing their provenance.
- Treating an instant one-off result as ownerless or replayable after it becomes saved project content.
- Retaining a procedural graph for a singular authored composition without a credible regeneration or reuse need.
- Scaling an AI-generated placement after checking only Actor centers, point counts, or a favorable screenshot.
- Counting a manual correction as evidence that the original generated candidate passed instead of recording an exception or fixing the responsible rule.
- Treating every exception as proof that the graph is wrong, or every graph failure as something to conceal with overrides.
- Allowing overrides to accumulate until they form a second, undocumented generator.
- Regenerating after a graph or asset change without checking orphaned, conflicting, or stale exceptions.
- Copying a distance threshold from a tutorial without recording units, source scale, bounds policy, and target viewing distance.
- Measuring distance between source centers while the rendered source meshes have materially different bounds or rotations.
- Assuming Nanite automatically replaces distance culling, streaming policy, instance budgeting, or target-platform profiling.
- Letting a terrain write feed the same generation's query implicitly, or treating a successful graph run as proof that repeated generation, partition seams, persistence, runtime parity, and rollback are safe.

## Research basis and further reading

The following sources document current Unreal Engine applications of these durable procedural principles. Their API names and feature status are version-sensitive; the design contract above should remain useful if the implementation changes:

- [Epic Games: Using PCG Generation Modes](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-pcg-generation-modes-in-unreal-engine) — partitioned, hierarchical, and runtime generation, source radii, scheduling, cleanup, and frame-time controls.
- [Epic Games: Using PCG with World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-pcg-with-world-partition-in-unreal-engine?lang=en-US) — Data Layer and HLOD assignment for generated actors.
- [Epic Games: PCG Runtime Generation Debugging](https://dev.epicgames.com/documentation/en-us/unreal-engine/pcg-runtime-generation-debugging) — runtime inspection, partition actors, and cache-related diagnostics.
- [Epic Games: World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine?lang=en-US) — streaming sources, actor loading policy, HLOD, and builder-oriented large-world workflows.

Additional current context:

- [Epic Games: Working with PCG and LLMs Using Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/working-with-pcg-and-llms-using-unreal-mcp-in-unreal-engine?lang=en-US) - a dated example of reference-driven procedural assistance, example reuse, and incremental supervision.
- [Epic Games: `RunPCGInstantGraph`](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PCGToolset/UPCGSpatialToolset/RunPCGInstantGraph?lang=en-US) - a version-sensitive implementation example of one-off graph execution; it does not define the durable lifetime contract.
- [Epic Games: PCG Node Reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-framework-node-reference-in-unreal-engine) - Distance, Surface Sampler, Get Landscape Data, and Static Mesh Spawner semantics; verify node options against the target engine version.
- [Epic Games: Nanite Virtualized Geometry](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.8) - Nanite streaming, supported features, and version-sensitive rendering limitations.
- [Epic Games: Cull Distance Volumes](https://dev.epicgames.com/documentation/en-us/unreal-engine/cull-distance-volumes-in-unreal-engine) - distance-cull configuration and popping checks for supported actor representations.
- [Epic Games: PCG Development Guides](https://dev.epicgames.com/documentation/en-us/unreal-engine/pcg-development-guides) — current PCG authoring and workflow context; verify feature names and maturity against the target engine version.
- [Epic Games: Unreal Engine 5.8 Release Notes](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-5-8-release-notes?application_version=5.8) — dated evidence for the Manual Edit tool, Data Overrides Panel, and experimental Data Override System; use these as implementations of the override contract, not as the durable principle itself.
- [Epic Games: PCG and Mesh Terrain](https://dev.epicgames.com/documentation/unreal-engine/pcg-and-mesh-terrain-in-unreal-engine) — version-sensitive query/write layers, priority and sub-priority, and feedback-loop considerations for PCG with Mesh Terrain; use the data-flow contract above rather than copying a node recipe.

## Related topics

World & Level Design; Automation & Python; Performance & Scalability; Production Pipeline; Validation, Testing & Debugging; AI-Assisted Development.
