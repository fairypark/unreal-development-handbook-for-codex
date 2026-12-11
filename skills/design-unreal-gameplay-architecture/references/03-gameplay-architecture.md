# 03 — Gameplay Architecture

## Purpose

Organize gameplay rules, state, input, persistence, networking, and presentation into responsibilities that remain correct across runtime transitions and project growth.

## Decision contrast: Distinguish feedback from authoritative gameplay

**Evidence class:** constructed teaching scenario; no measured production outcome is claimed.

**Situation.** A door should react promptly to interaction. In one design a local effect opens the door; in another the same local effect also awards a persistent multiplayer reward.

**Choice and reason.** Keep responsive presentation separate from the authority that validates and commits the reward. Otherwise a repeated or rejected interaction can appear to create progression that the owning system never accepted.

**When the choice changes.** A purely cosmetic local prop does not require a replicated progression system. The required authority follows the consequence, not the fact that both examples use a door.

**Smallest useful test.** Exercise acceptance, rejection, repeated input, and late observation. Check presentation and authoritative state separately, including recovery when the local anticipation was wrong.

## Intent

Design from the player experience and authority model rather than from a catalog of Gameplay Framework classes.

## Design workflow

1. State player actions, rules, outcomes, and invalid states.
2. Identify participating systems, actors, data, UI, and services.
3. Assign authority for decisions and ownership for durable state.
4. Separate input interpretation, gameplay policy, execution, feedback, and presentation.
5. Define creation, initialization, possession, travel, respawn, teardown, save, load, reconnect, and failure paths as applicable.
6. Map communication direction and data contracts.
7. Decide persistence and replication boundaries before implementation.
8. Choose Gameplay Framework roles, components, subsystems, data assets, Blueprint, or C++ only after the responsibility map is stable.

## Key boundaries

- Keep transient visual state separate from authoritative gameplay state.
- Avoid placing unrelated persistent policy on short-lived actors.
- Distinguish per-player, per-match, per-world, and application-lifetime state.
- Prefer explicit events or interfaces over repeated casts and hidden searches.
- Make server authority, client prediction, reconciliation, and late-join behavior deliberate when networking applies.
- Give save data a versioned contract rather than serializing incidental runtime structure.

### State and input in UE 5.9

**Constructed cases.** A courier switches StateTree roots from delivery to return. In 5.9, global tasks and evaluators retain data across that switch. Keep the courier's identity, but check that the old destination is cleared by the owner of the route. Compare an ordinary transition with a forced one while the destination is unavailable. A forced transition skips entry conditions, so reserve it for a caller that can establish the required state. When a state stalls, check which tasks contribute to completion before changing its timing.

For a modal inventory using Common UI and Enhanced Input (Beta routing changes), decide which actions remain live behind the menu. An activatable widget can change active input modes. Open a nested dialog, dismiss it with a controller and close the inventory. Verify focus returns one layer at a time and the dismiss action never also activates the world. A nonmodal overlay may intentionally retain movement. Check for competing controller and widget policies before adding another input handler. [Epic's 5.9 framework changes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes)

### Identity readiness and storage conflict

A save operation has two separate decisions: which user and state authority it addresses, and which storage capability can commit it. Keep gameplay-state ownership separate from local platform saves, per-user cloud-file transport, and server-authoritative state. Do not infer a universal cloud or conflict policy from a successful save call.

Before save, load, or synchronization, record the capability contract at the boundary that can change the outcome:

- **Identity readiness:** stable local-platform-user and online-account mapping, state or slot scope, login and user-switch timing, and whether the selected storage supports the required user multiplicity. An integer user index or implicit login is not a portable identity guarantee.
- **Authority and revision:** the selected source of truth (local, cloud, server, or an explicit hybrid), backend or source revision, optional hash or timestamp, and the rule for stale data.
- **Operation lineage:** request and attempt identity, ordering, cancellation, retry and idempotence behavior, and whether completion means locally accepted, remotely acknowledged, or durably committed.
- **Storage capabilities:** atomicity scope, lock or exclusive ownership, conditional-write or merge behavior, offline and reconnect behavior, quotas, retention, and deletion or export semantics. If the service does not expose a capability, classify it as unknown and define project-owned behavior.
- **Conflict and recovery:** missing, unsupported, unavailable, corrupt, stale, concurrent, partial, and unknown states; the project or platform owner of selection or merge policy; preservation of both candidates and the original; and the invariant and recovery checks required before accepting the chosen state.

Test user switch during I/O, stale local/cloud data, concurrent or repeated writes, offline and reconnect, ambiguous acknowledgement, lock loss or another device, and crash or interruption between local commit and remote acknowledgement. Chapter 12 and Chapter 13 separately own transport, payload/runtime, migration, release, and rollback verdicts; Chapter 14 owns the responsible owner and approval boundary.

## Replication strategy is an architecture decision

Choose a replication strategy from the authority model, actor population, relevancy rules, update rates, late-join and reconnect requirements, prediction and reconciliation behavior, server cost, and migration constraints. Player count alone is not a sufficient decision rule, and a newer or more scalable system does not remove the need to define gameplay ownership.

| Strategy | Fit to investigate | Trade-offs to validate |
| --- | --- | --- |
| Generic Replication | A small or medium population, a straightforward relevancy model, or a compatibility-first baseline. | Per-object update and relevancy cost, bandwidth, late join, and whether growing actor counts make the baseline unsustainable. |
| Replication Graph | A large actor population with spatial, group, or connection-specific relevancy that benefits from an explicit routing model. | Graph ownership, dynamic membership, lifecycle and debugging complexity, driver compatibility, and CPU cost under movement or reconnect. |
| Iris | A project that needs shared serialization, filtering, prioritization, or a deliberate migration to the Iris replication model. | Opt-in and migration boundaries, filtering and prioritization semantics, dirty-state behavior, subobject contracts, compatibility, and rollback or fallback strategy. |

Treat Iris as an implementation option that must pass the project's architecture and production gates, not as a default chosen from a maturity label. Public documentation and release material can describe different audiences or support states; record the target engine version, license or distribution context, feature maturity source, selected driver, and project acceptance evidence in the production contract. Do not treat Replication Graph and Iris as interchangeable assumptions: their ownership, filtering, prioritization, and migration boundaries must be designed and tested explicitly.

## Validation checklist

- Normal player flow and invalid transitions.
- Ownership during spawn, possession, travel, respawn, and teardown.
- Save/load compatibility and missing or old data.
- Authority conflicts, latency, reconnect, and late join when relevant.
- The selected replication strategy and rejected alternatives, including engine version and migration constraints.
- Relevancy, filtering, prioritization, bandwidth, server CPU, prediction, reconciliation, late join, and reconnect under representative load.
- Replicated subobjects, travel, save/load, teardown, and failure recovery with the selected replication driver.
- A documented fallback, migration, or rollback path when the replication strategy or engine version changes.
- UI and presentation consistency without becoming authoritative.
- Automated domain tests plus representative PIE or runtime scenarios.
- Recovery from partial initialization and external-service failure.

## Common mistakes

- Treating `GameMode`, `GameState`, `PlayerState`, or a subsystem name as sufficient design reasoning.
- Keeping important state on an object whose lifecycle is shorter than the state.
- Mixing presentation callbacks with game-rule authority.
- Adding replication after designing a single-player ownership model.
- Using a global singleton to avoid defining a real boundary.
- Selecting a replication system because an upstream release label says it is ready, without recording audience, version, license, or project evidence.
- Measuring packet throughput while missing gameplay correctness, late join, reconnect, or migration behavior.
- Combining Replication Graph and Iris assumptions without a clear driver, ownership, and fallback contract.

## Research basis and further reading

- [Epic Games: Networking Overview](https://dev.epicgames.com/documentation/unreal-engine/networking-overview-for-unreal-engine?lang=en-US) — identifies Generic Replication, Replication Graph, and Iris as separate replication systems and recommends choosing deliberately from their trade-offs.
- [Epic Games: Replication Graph](https://dev.epicgames.com/documentation/unreal-engine/replication-graph-in-unreal-engine?lang=en-US) — describes persistent, shared actor-list routing for large numbers of actors and connections; use the production fit and CPU claims as hypotheses to measure in the project.
- [Epic Games: Introduction to Iris](https://dev.epicgames.com/documentation/unreal-engine/introduction-to-iris-in-unreal-engine) — documents Iris as opt-in and explains its authority, state, filtering, prioritization, and migration context.
- [Epic Games: USaveGame](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/USaveGame) — project-defined save-state objects and slot-based persistence; it does not define cloud conflict resolution.
- [Epic Games: ISaveGameSystem](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/ISaveGameSystem?lang=en-US) — platform or generic save-system boundary, user capability, and asynchronous completion; storage-specific ownership and merge semantics remain outside the common interface.
- [Epic Games: User File Interface](https://dev.epicgames.com/documentation/unreal-engine/user-file-interface-in-unreal-engine) — UE 5.8 per-user backend file operations, including create-or-overwrite behavior; this Beta interface does not establish a universal conditional-write or conflict policy.
- [Epic Games: Auth Interface](https://dev.epicgames.com/documentation/unreal-engine/auth-interface-in-unreal-engine?lang=en-US) — separates `PlatformUserId`, online `AccountId`, and login status; identity readiness is distinct from save authority.
- [Microsoft: XGameSave API overview](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/game-save/xgamesave?view=gdk-2604) — a platform-specific example of locks, atomic updates, offline mode, and user-facing conflict resolution; do not generalize its semantics to every Unreal storage path.

## Related topics

Project & System Architecture; Blueprint; C++; Validation, Testing & Debugging; Performance & Scalability; Production Pipeline.
