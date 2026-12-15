# Harmonizer Semantic Lexicon (`v0.1.0`)

<!-- Generated deterministically from lexicon.json by tools/lexicon.py render. Do not edit by hand. -->

Tight operational definitions for Harmonizer Protocol and Human AI Cockpit. Built so inbound AI seats and human collaborators share one exact vocabulary without drift.

## Inbound Seat Scale-Up (Dense Boot)

Every word below names a load-bearing coordination boundary, artifact, or verification rule. Using them loosely causes silent clobbering, self-grading, or stale handoffs.

1. Read this lexicon brief so operational nouns (seat, delta, kappa, flag, freeze, audit, receipt) carry exact meaning.
2. Read the project START_HERE.md (or workspace entry guide) for local scope, rules, and privacy boundaries.
3. Run `seat_flag.py pickup --seat <seat> --repo <id> --brief` (or full `pickup` on catchup) to inspect the live delta, peer runs, and active freezes.
4. Locate canonical files with `where.py find <query>` before poking directories manually.
5. Before editing or running substantial work, open a tracked run with `seat_flag.py start --seat <seat> --repo <id> --task "..." --mode <mode> --role <role> --json` and acquire `matrix_freeze.py freeze` for shared writes.
6. Execute within authorized scope and verify with real project commands (tests, linters, schema/link checks) to produce a concrete receipt.
7. Release freezes (`matrix_freeze.py thaw`) and close your run (`seat_flag.py stop --run-id <id> --knows "..." --last-action "..." --next "..."`) leaving a clean forward_node for the next seat.

## Quick Reference Table

| Term | Operational Definition | Not This |
|---|---|---|
| **Human Lead** (`human`, `owner`) | The accountable human who sets objectives, resolves material disagreements, and holds sole final clearance for external, public-facing, published, or commercial actions. | An optional reviewer or one peer vote inside an AI majority. |
| **Seat** (`executor`, `worker_seat`) | One distinct model thread, CLI agent, or operator identity participating in a shared workspace under its own checkpoint record. | A permanent rank or a synonym for a vendor company; multiple parallel threads from one model use versioned seat IDs. |
| **Role** (`builder`, `auditor`) | The bounded function a seat holds for one specific run: builder (implements and tests), auditor (challenges from a fresh context), third_man (blind reads or isolated slices), orchestrator (delegates), or watchman (monitors drift). | A permanent job title; roles rotate across rounds, and authoring any edit disqualifies that seat from auditing that revision. |
| **Cross-Family** (`cross-family`, `independent_family`) | Independent review performed by a different model family than the author or repairer (for example, GPT/Codex auditing Gemini or Claude) rather than another thread of the same model. | Opening a fresh tab of the same model and calling it independent clearance. |
| **Mode** (`gsd`, `do-it-right`) | One of three explicit coordination levels: `gsd` (fast_solo, default for routine reversible work), `do-it-right` (audit_prep, automatic in any auditing context), and `beast` (campaign_multi_agent for concurrent multi-seat ownership). | Permission to skip start/stop knowledge flags, bypass freezes on shared writes, or skip human clearance. |
| **Delta** (`project_delta`, `commit_delta`) | The verified set of changes (Git commits, checked file states, resolved findings, and new open threads) accumulated since a seat's last checkpoint. | A verbose diary, full history summary, or unverified claim of what probably changed. |
| **Kappa** (`kappas`, `audit_kappa`) | An obvious, concrete forward-facing plan directly entailed by an audit, drift check, or verification finding — scoped clearly enough to execute or triage immediately. | Speculative brainstorming, vague wishlist items, or ungrounded feature ideas. |
| **Knowledge Flag** (`seat_flag`, `checkpoint`) | A per-seat machine-readable checkpoint (`pickup` -> `start` -> `stop` or read-only `plant`) recording the exact `repo_head`, `run_id`, `mode`, `role`, verified state (`knows_up_to`), and next step (`forward_node`). | A write lock, push authorization, or a file ever committed inside a public repository (public flags live only in the private Zone). |
| **Forward Node** (`next_node`, `next_step`) | The structured next-step pointer (`--next`, `--next-depth`, `--next-breadth`) attached to a stopped flag naming the exact next action, drill-down commands/done criteria, and affected coordinates or paths. | A long prose summary or an open-ended TODO list without concrete done criteria. |
| **Freeze (Lease)** (`lease`, `matrix_freeze`) | A time-bounded cooperative write reservation over a file (`FILE:...`), matrix coordinate (`R#·T#`), or shared target (`SINGLETON:<name>`) acquired before editing and thawed immediately after verification. | A remote GitHub branch lock or a permanent claim; expired or abandoned leases require explicit check before takeover. |
| **The Zone** (`audit_lane`, `handoff_zone`) | The private, local-only handoff boundary (`audit_lane/`) holding mission locks, cross-seat audit packets, outbox patches, public-repo seat flags, and board state outside every public Git history. | A tracked public repo, a long-term archive for settled clutter, or a substitute for pushing verified code to Git. |
| **Inbound Scale-Up** (`scale_up`, `seat_boot`) | The minimal deterministic boot sequence bringing a fresh thread or executor from zero context to verified execution: lexicon brief -> START_HERE -> pickup -> where -> start/freeze -> execute & verify -> thaw/stop. | Long unstructured prompting or letting a fresh thread edit shared files before checking HEAD and peer flags. |
| **Audit** (`adversarial_audit`, `independent_review`) | An adversarial check by an eligible separate seat verifying claims against actual code, data, math, primary sources, and live replays, returning a calibrated verdict (`APPROVE`, `APPROVE WITH FIXES`, or `BLOCK`) with severity-ranked findings. | Polite sign-off, tone-polishing, or a self-review by the seat that authored or repaired the revision. |
| **Receipt** (`verification_receipt`, `proof_receipt`) | A concrete, reproducible verification record naming exact commit or file hashes, commands executed, observed pass/fail outputs, and explicit unchecked scope. | An unrun test claim, a passing build treated as semantic proof, or a summary omitting what was not tested. |
| **Blind First Read** (`blind_read`, `blind_audit`) | Recording a reviewing seat's independent critique of an artifact before exposing it to any prior seat's verdict or findings. | Summarizing or rubber-stamping an earlier audit report. |
| **Claim Closure** (`source_bounded_derivation`, `politely_rule`) | The strict rule that any derivative artifact (summary, bridge, visualizer, or social card) may carry only claims, numbers, and citations grounded in its pinned source revision and must state its unreviewed derivative status rather than inheriting source approval. | Creative extrapolation, unpinned paraphrasing, or copying an author's voice without explicit request. |
| **Guard** (`fail_closed_guard`, `repo_guard`) | A deterministic, machine-checked precondition or postcondition (`exit_code`, schema rule, IP-boundary scan, hash pin, or regex check) that fails closed before an unsafe, leaked, or drifted state propagates. | A soft reminder in prose or a bypassed git hook (`--no-verify`). |
| **Abstraction Trial** (`abstraction_interaction`, `sealed_prediction`) | A compact alignment check for resolving conceptual corrections: state the intended relation, the nearest plausible misunderstanding, one concrete differentiating case, and (in blind rounds) a sealed SHA-256 prediction scored separately on verdict, explanation, and external test. | Saying 'got it!' without naming a concrete case where competing readings split. |
| **The Matrix** (`take_matrix`, `knowledge_matrix`) | A living topics-by-resolutions grid where each row (`R#`) is one subject and each column (`T1`-`T4`) is a coupled resolution of the same underlying inquiry. | A ranked priority list (row numbers carry no ranking) or a loose blog of disconnected essays. |
| **Coordinate** (`coord`, `matrix_coord`) | The address `R#·T#` (such as `R38·T3`) identifying one specific topic-tier cell, tied to its exact normalized source revision hash and separate human (`H#`) and model (`L#`) approval counts. | A static proof stamp; any material edit produces a new revision hash and resets current counts. |
| **Tier** (`t1`, `t2`) | One coupled reading resolution in the Matrix: `T1` Quick Take (minutes), `T2` Long Take (full narrative or dossier), `T3` / `C3` Working Paper (formal methods, proofs, citations, Zenodo DOI), and `T4` Source Trail (neutral literature bridge, outside approval counts). | Independent versions allowed to silently diverge in core claims. |
| **1-Page Visualizer** (`viz`, `one_page_visualizer`) | A single-page, print-calibrated schematic and section legend (`blog/viz/<slug>.html`) derived strictly from a live `T3` working paper, pinning source revision hash and explicit unreviewed AI-derivative disclosure. | Visual-first AI art detached from equations, or a substitute for reading/auditing the full `T3` paper. |
| **Dual-Usable** (`dual-usable`, `dual_usable_compression`) | An artifact engineered to be simultaneously clean and legible to human readers and structured/verifiable by machines with minimal redundancy and explicit boundary contracts. | Prose-only docs that silently rot out of sync with code, or opaque machine blobs no human can audit. |
| **Contradoxy** (`observer_paradox`) | The observer-side paradox created by drawing a real operational distinction and then treating that label so literally that reality is forced to pick one side even when no available observable differs. | A formal logical contradiction inside a mathematical proof. |
| **Human-Prompt + LLM-Projection** (`c3_sop`, `prompt_bridge`) | The forward operating procedure for Column 3 working papers: lead with the verbatim, unedited human prompt text labeled full human, add an explicit authorship bridge, then present the LLM-enhanced formal projection integrated onto existing Matrix nodes with scope boundaries. | Blending unattributed AI prose into human text or faking exact-text human read counts (`H1`) on unread LLM projections. |

## Actors, Roles & Modes

Who is acting, what boundary binds them in this run, and how much coordination overhead applies.

### `human_lead` — Human Lead
- **Definition:** The accountable human who sets objectives, resolves material disagreements, and holds sole final clearance for external, public-facing, published, or commercial actions.
- **Why:** Prevents AI seats from self-authorizing irreversible external releases or averaging away genuine value trade-offs.
- **Not this:** An optional reviewer or one peer vote inside an AI majority.
- **Enforced by:** Harmonizer clearance invariant; `cross_invoke.py --authorized-by`; human sign-off rules.
- **Aliases:** `human`, `owner`

### `seat` — Seat
- **Definition:** One distinct model thread, CLI agent, or operator identity participating in a shared workspace under its own checkpoint record.
- **Why:** Gives every parallel or cross-model actor clear provenance, non-overlapping flags, and attributable edits.
- **Not this:** A permanent rank or a synonym for a vendor company; multiple parallel threads from one model use versioned seat IDs.
- **Enforced by:** `seat_flag.py --seat`; `hzm check --seat`; `cross_invoke.py` seat registry.
- **Aliases:** `executor`, `worker_seat`

### `role` — Role
- **Definition:** The bounded function a seat holds for one specific run: builder (implements and tests), auditor (challenges from a fresh context), third_man (blind reads or isolated slices), orchestrator (delegates), or watchman (monitors drift).
- **Why:** Separates authoring from independent verification so no seat grades its own edits or repairs.
- **Not this:** A permanent job title; roles rotate across rounds, and authoring any edit disqualifies that seat from auditing that revision.
- **Enforced by:** `seat_flag.py start --role`; `campaign.py` non-self-clearance checks.
- **Aliases:** `builder`, `auditor`, `third_man`, `orchestrator`, `watchman`

### `cross_family` — Cross-Family
- **Definition:** Independent review performed by a different model family than the author or repairer (for example, GPT/Codex auditing Gemini or Claude) rather than another thread of the same model.
- **Why:** Reduces correlated blind spots, shared-prior sycophancy, and rubber-stamping across identical weights.
- **Not this:** Opening a fresh tab of the same model and calling it independent clearance.
- **Enforced by:** `seat_flag.py pickup` family warnings; `cross_invoke.py` `_effective_model_family` gate.
- **Aliases:** `cross-family`, `independent_family`

### `mode` — Mode
- **Definition:** One of three explicit coordination levels: `gsd` (fast_solo, default for routine reversible work), `do-it-right` (audit_prep, automatic in any auditing context), and `beast` (campaign_multi_agent for concurrent multi-seat ownership).
- **Why:** Matches coordination ceremony to real stakes and concurrency instead of forcing heavyweight process on trivial tasks or skipping rigor on audits.
- **Not this:** Permission to skip start/stop knowledge flags, bypass freezes on shared writes, or skip human clearance.
- **Enforced by:** `seat_flag.py start --mode`; `harmonizer` Operating Modes rules.
- **Aliases:** `gsd`, `do-it-right`, `beast`, `operating_mode`


## State, Handoffs & Concurrency

How live state moves cleanly between threads and models without clobbering or context bloat.

### `delta` — Delta
- **Definition:** The verified set of changes (Git commits, checked file states, resolved findings, and new open threads) accumulated since a seat's last checkpoint.
- **Why:** Lets any returning or inbound seat catch up in seconds from concrete diffs instead of re-reading entire repositories or chat logs.
- **Not this:** A verbose diary, full history summary, or unverified claim of what probably changed.
- **Enforced by:** `seat_flag.py pickup`; `.hzm/PROJECT_DELTA.md`.
- **Aliases:** `project_delta`, `commit_delta`

### `kappa` — Kappa
- **Definition:** An obvious, concrete forward-facing plan directly entailed by an audit, drift check, or verification finding — scoped clearly enough to execute or triage immediately.
- **Why:** Turns audit receipts and drift diagnostics into high-leverage execution queues instead of letting verified fixes rot in outbox folders.
- **Not this:** Speculative brainstorming, vague wishlist items, or ungrounded feature ideas.
- **Enforced by:** Audit receipts, drift checkers (`sync_workspace_tools.py --check`, `edition_check.py`), and `forward_node` handoffs.
- **Aliases:** `kappas`, `audit_kappa`

### `flag` — Knowledge Flag
- **Definition:** A per-seat machine-readable checkpoint (`pickup` -> `start` -> `stop` or read-only `plant`) recording the exact `repo_head`, `run_id`, `mode`, `role`, verified state (`knows_up_to`), and next step (`forward_node`).
- **Why:** Prevents seats from acting on stale context and lets peers see active runs, blocked threads, and exact checked commits across private and public repos.
- **Not this:** A write lock, push authorization, or a file ever committed inside a public repository (public flags live only in the private Zone).
- **Enforced by:** `seat_flag.py`; HZP-0004.
- **Aliases:** `seat_flag`, `checkpoint`

### `forward_node` — Forward Node
- **Definition:** The structured next-step pointer (`--next`, `--next-depth`, `--next-breadth`) attached to a stopped flag naming the exact next action, drill-down commands/done criteria, and affected coordinates or paths.
- **Why:** Lets the next inbound executor start at full speed on the exact right file and command without burning context rediscovering the handoff.
- **Not this:** A long prose summary or an open-ended TODO list without concrete done criteria.
- **Enforced by:** `seat_flag.py stop --next --next-depth --next-breadth`; `seat_flag.py pickup --task`.
- **Aliases:** `next_node`, `next_step`

### `freeze` — Freeze (Lease)
- **Definition:** A time-bounded cooperative write reservation over a file (`FILE:...`), matrix coordinate (`R#·T#`), or shared target (`SINGLETON:<name>`) acquired before editing and thawed immediately after verification.
- **Why:** Stops concurrent local seats from colliding on shared pages, generated catalogs, or public site builds.
- **Not this:** A remote GitHub branch lock or a permanent claim; expired or abandoned leases require explicit check before takeover.
- **Enforced by:** `matrix_freeze.py freeze|check|thaw|status` (exit code 4 on conflict); HZP-0003.
- **Aliases:** `lease`, `matrix_freeze`, `reservation`

### `zone` — The Zone
- **Definition:** The private, local-only handoff boundary (`audit_lane/`) holding mission locks, cross-seat audit packets, outbox patches, public-repo seat flags, and board state outside every public Git history.
- **Why:** Keeps multi-agent coordination metadata, draft patches, and private review trails strictly separated from public repositories.
- **Not this:** A tracked public repo, a long-term archive for settled clutter, or a substitute for pushing verified code to Git.
- **Enforced by:** `audit_lane.py`; `repo_guard.py`; `.gitignore` and `pyproject.toml` exclusion rules.
- **Aliases:** `audit_lane`, `handoff_zone`

### `inbound_scale_up` — Inbound Scale-Up
- **Definition:** The minimal deterministic boot sequence bringing a fresh thread or executor from zero context to verified execution: lexicon brief -> START_HERE -> pickup -> where -> start/freeze -> execute & verify -> thaw/stop.
- **Why:** Makes spinning up a new thread, model, or collaborator fast, repeatable, and drift-free without pasting raw chat history.
- **Not this:** Long unstructured prompting or letting a fresh thread edit shared files before checking HEAD and peer flags.
- **Enforced by:** `lexicon.py brief`; `START_HERE.md`; `WORKSPACE.md`; `hzm-new-seat.json`.
- **Aliases:** `scale_up`, `seat_boot`, `onboarding`


## Evidence, Audits & Boundaries

How claims are challenged, checked, and fenced against self-grading or silent inflation.

### `audit` — Audit
- **Definition:** An adversarial check by an eligible separate seat verifying claims against actual code, data, math, primary sources, and live replays, returning a calibrated verdict (`APPROVE`, `APPROVE WITH FIXES`, or `BLOCK`) with severity-ranked findings.
- **Why:** Catches real bugs, overclaims, leakage, and silent drift before release; any auditing context automatically upgrades mode to `do-it-right`.
- **Not this:** Polite sign-off, tone-polishing, or a self-review by the seat that authored or repaired the revision.
- **Enforced by:** `scientific-audit`; `check_review.py`; `cross_invoke.py --mode read-only`.
- **Aliases:** `adversarial_audit`, `independent_review`

### `receipt` — Receipt
- **Definition:** A concrete, reproducible verification record naming exact commit or file hashes, commands executed, observed pass/fail outputs, and explicit unchecked scope.
- **Why:** Replaces vague confidence ('looks good', 'all fixed') with checkable evidence any other seat or human can replay.
- **Not this:** An unrun test claim, a passing build treated as semantic proof, or a summary omitting what was not tested.
- **Enforced by:** `guarded_run.py`; `reproducible-handoff`; `seat_flag.py stop --checks`.
- **Aliases:** `verification_receipt`, `proof_receipt`

### `blind_first_read` — Blind First Read
- **Definition:** Recording a reviewing seat's independent critique of an artifact before exposing it to any prior seat's verdict or findings.
- **Why:** Eliminates anchoring bias so independent auditors surface distinct failure modes instead of echoing the first reviewer.
- **Not this:** Summarizing or rubber-stamping an earlier audit report.
- **Enforced by:** Harmonizer Section 4; `check_review.py` prior-verdict disclosure fields.
- **Aliases:** `blind_read`, `blind_audit`

### `claim_closure` — Claim Closure
- **Definition:** The strict rule that any derivative artifact (summary, bridge, visualizer, or social card) may carry only claims, numbers, and citations grounded in its pinned source revision and must state its unreviewed derivative status rather than inheriting source approval.
- **Why:** Stops compression or formatting passes from silently inventing claims, dropping qualifiers, or laundering human approval onto AI-generated derivatives.
- **Not this:** Creative extrapolation, unpinned paraphrasing, or copying an author's voice without explicit request.
- **Enforced by:** HZP-0002 (`HZP-0002-source-bounded-derivation.md`); `build_visualizers.py --check`.
- **Aliases:** `source_bounded_derivation`, `politely_rule`

### `guard` — Guard
- **Definition:** A deterministic, machine-checked precondition or postcondition (`exit_code`, schema rule, IP-boundary scan, hash pin, or regex check) that fails closed before an unsafe, leaked, or drifted state propagates.
- **Why:** Enforces invariants mechanically instead of hoping prompts or human attention catch every regression.
- **Not this:** A soft reminder in prose or a bypassed git hook (`--no-verify`).
- **Enforced by:** `guarded_run.py`; `repo_guard.py`; `hzm check`; `.git/hooks/pre-push`.
- **Aliases:** `fail_closed_guard`, `repo_guard`

### `abstraction_trial` — Abstraction Trial
- **Definition:** A compact alignment check for resolving conceptual corrections: state the intended relation, the nearest plausible misunderstanding, one concrete differentiating case, and (in blind rounds) a sealed SHA-256 prediction scored separately on verdict, explanation, and external test.
- **Why:** Distinguishes genuine structural understanding from fluent conversational nodding when working out hard ideas.
- **Not this:** Saying 'got it!' without naming a concrete case where competing readings split.
- **Enforced by:** `check_abstraction.py` (`seal` and `score`); Harmonizer Abstraction Interaction.
- **Aliases:** `abstraction_interaction`, `sealed_prediction`


## Matrix & Dual-Usable Artifacts

How living multi-resolution knowledge artifacts are addressed, compressed, and visually summarized.

### `matrix` — The Matrix
- **Definition:** A living topics-by-resolutions grid where each row (`R#`) is one subject and each column (`T1`-`T4`) is a coupled resolution of the same underlying inquiry.
- **Why:** Couples rapid public orientation to deep formal working papers and literature bridges so detail scales on demand without drifting apart.
- **Not this:** A ranked priority list (row numbers carry no ranking) or a loose blog of disconnected essays.
- **Enforced by:** `matrix.py`; `edition_check.py`; `tools/check_matrix.py`; `MATRIX_COORDINATES.md`.
- **Aliases:** `take_matrix`, `knowledge_matrix`

### `coordinate` — Coordinate
- **Definition:** The address `R#·T#` (such as `R38·T3`) identifying one specific topic-tier cell, tied to its exact normalized source revision hash and separate human (`H#`) and model (`L#`) approval counts.
- **Why:** Gives humans and AI seats an unambiguous shorthand pointer for freezes, reviews, approvals, and cross-references.
- **Not this:** A static proof stamp; any material edit produces a new revision hash and resets current counts.
- **Enforced by:** `matrix.py locate`; `approvals.py`; `MATRIX_COORDINATES.md`.
- **Aliases:** `coord`, `matrix_coord`

### `tier` — Tier
- **Definition:** One coupled reading resolution in the Matrix: `T1` Quick Take (minutes), `T2` Long Take (full narrative or dossier), `T3` / `C3` Working Paper (formal methods, proofs, citations, Zenodo DOI), and `T4` Source Trail (neutral literature bridge, outside approval counts).
- **Why:** Matches reading depth to attention budget while keeping every summary traceable to a falsifiable working paper.
- **Not this:** Independent versions allowed to silently diverge in core claims.
- **Enforced by:** `edition_article.py`; `edition_check.py`; `doi-register.html`.
- **Aliases:** `t1`, `t2`, `t3`, `t4`, `c3`

### `visualizer` — 1-Page Visualizer
- **Definition:** A single-page, print-calibrated schematic and section legend (`blog/viz/<slug>.html`) derived strictly from a live `T3` working paper, pinning source revision hash and explicit unreviewed AI-derivative disclosure.
- **Why:** Lets a reader grasp a paper's mechanism, primitives, and falsification fence in seconds without decorative clipart or invented claims.
- **Not this:** Visual-first AI art detached from equations, or a substitute for reading/auditing the full `T3` paper.
- **Enforced by:** `build_visualizers.py --check` (anchor, XML SVG, provenance, and source-revision staleness checks).
- **Aliases:** `viz`, `one_page_visualizer`

### `dual_usable` — Dual-Usable
- **Definition:** An artifact engineered to be simultaneously clean and legible to human readers and structured/verifiable by machines with minimal redundancy and explicit boundary contracts.
- **Why:** Eliminates translation drift between human docs and executable checks (for example, `lexicon.json` rendering and validating `LEXICON.md`).
- **Not this:** Prose-only docs that silently rot out of sync with code, or opaque machine blobs no human can audit.
- **Enforced by:** Single-source-of-truth generators paired with `--check` parity tests (`lexicon.py check`, `edition_check.py`).
- **Aliases:** `dual-usable`, `dual_usable_compression`

### `contradoxy` — Contradoxy
- **Definition:** The observer-side paradox created by drawing a real operational distinction and then treating that label so literally that reality is forced to pick one side even when no available observable differs.
- **Why:** Keeps theoretical and engineering debates anchored to concrete differentiating experiments instead of arguing over labels.
- **Not this:** A formal logical contradiction inside a mathematical proof.
- **Enforced by:** Operational-state framing (R38) and explicit differentiating-test requirements across audits and working papers.
- **Aliases:** `observer_paradox`

### `human_prompt_bridge` — Human-Prompt + LLM-Projection
- **Definition:** The forward operating procedure for Column 3 working papers: lead with the verbatim, unedited human prompt text labeled full human, add an explicit authorship bridge, then present the LLM-enhanced formal projection integrated onto existing Matrix nodes with scope boundaries.
- **Why:** Preserves exact human voice and intent without dilution while keeping LLM formalization, cross-node synthesis, and review/read counts cleanly separated and auditable.
- **Not this:** Blending unattributed AI prose into human text or faking exact-text human read counts (`H1`) on unread LLM projections.
- **Enforced by:** Matrix `rows/README.md` C3 SOP; `R25` version-bound approval rules; `HZP-0002`.
- **Aliases:** `c3_sop`, `prompt_bridge`
