# Formal Conjectures submissions

15 December 2026 · [Declaration ledger](PROGRESS.md) · [Lean audit and source credits](replay/README.md)

This table covers the 28 statements reproduced in Lean. The last column tracks proposals for the same statement. An open proposal can use a different argument, depend on another result, or only update a citation. Its presence does not mean the upstream project has accepted a proof. Contributors to the proof files are credited separately in the [replay report](replay/README.md).

- **One new pull request.** [#10563](https://github.com/google-deepmind/formal-conjectures/pull/10563) supplies an in-place gcd certificate for [TheWaler's counterexample](https://lefttosolve.com/p/OeisA157237.conjecture). The [Lean build](https://github.com/google-deepmind/formal-conjectures/actions/runs/49479438287), [header check](https://github.com/google-deepmind/formal-conjectures/actions/runs/49479438248) and [workflow security check](https://github.com/google-deepmind/formal-conjectures/actions/runs/49479438295) passed. The PR is open.
- **24 other statements** already have a related open proposal. These proposals belong to their original authors. No duplicate was submitted.
- **Three long formalizations** lack a matching PR in our search. We found no corresponding Palomar record to cite under the [proof contribution guidelines](https://github.com/google-deepmind/formal-conjectures/blob/main/PROOFS.md). We have not submitted third-party work to the registry.

| Row | Statement | Verification in this project | Formal Conjectures |
|---:|---|---|---|
| 41 | [`OeisA46969.conjecture1`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/46969.lean#L125) | Verified proof | [#7982](https://github.com/google-deepmind/formal-conjectures/pull/7982) by zedansoorya-ui |
| 55 | [`OeisA69004.conjecture2.variants.without_upper_bound`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/69004.lean#L118) | Verified refutation | [#8674](https://github.com/google-deepmind/formal-conjectures/pull/8674) by wiseguy325 |
| 71 | [`OeisA79727.conjecture1`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/79727.lean#L68) | Verified proof | [#8761](https://github.com/google-deepmind/formal-conjectures/pull/8761) by wiseguy325 |
| 72 | [`OeisA79727.conjecture2`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/79727.lean#L77) | Verified proof | [#8761](https://github.com/google-deepmind/formal-conjectures/pull/8761) by wiseguy325 |
| 73 | [`OeisA79727.conjecture4`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/79727.lean#L96) | Verified proof | [#8790](https://github.com/google-deepmind/formal-conjectures/pull/8790) by wiseguy325 |
| 84 | [`OeisA92243.conjecture1`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/92243.lean#L88) | Verified proof | [#8626](https://github.com/google-deepmind/formal-conjectures/pull/8626) by wiseguy325 |
| 92 | [`OeisA100800.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/100800.lean#L87) | Verified proof | No matching PR found |
| 114 | [`OeisA110566.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/110566.lean#L78) | Verified refutation | [#8718](https://github.com/google-deepmind/formal-conjectures/pull/8718) by miraleung |
| 118 | [`OeisA111291.colton_conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/111291.lean#L102) | Verified proof | [#7725](https://github.com/google-deepmind/formal-conjectures/pull/7725) by leandrejack-afk |
| 123 | [`OeisA113258.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/113258.lean#L57) | Verified refutation | No matching PR found |
| 127 | [`OeisA114137.conjecture2`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/114137.lean#L114) | Verified refutation | [#8071](https://github.com/google-deepmind/formal-conjectures/pull/8071) by samuelburbulla |
| 133 | [`OeisA117531.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/117531.lean#L127) | Verified proof | [#8208](https://github.com/google-deepmind/formal-conjectures/pull/8208) by laughingbear |
| 147 | [`OeisA157237.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/157237.lean#L79) | Verified refutation | [#10563](https://github.com/google-deepmind/formal-conjectures/pull/10563) by AItoBit |
| 153 | [`OeisA160324.conjecture5`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/160324.lean#L110) | Verified refutation | No matching PR found |
| 159 | [`OeisA179537.conjecture2`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/179537.lean#L79) | Verified proof | [#8673](https://github.com/google-deepmind/formal-conjectures/pull/8673) by wiseguy325 |
| 160 | [`OeisA179537.conjecture4`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/179537.lean#L99) | Verified proof | [#8673](https://github.com/google-deepmind/formal-conjectures/pull/8673) by wiseguy325 |
| 170 | [`OeisA190969.conjecture_1`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/190969.lean#L74) | Verified proof | [#8760](https://github.com/google-deepmind/formal-conjectures/pull/8760) by wiseguy325 |
| 180 | [`OeisA208425.conjecture_2`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/208425.lean#L72) | Verified proof | [#8670](https://github.com/google-deepmind/formal-conjectures/pull/8670) by wiseguy325 |
| 181 | [`OeisA208425.conjecture_3`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/208425.lean#L83) | Verified proof | [#8670](https://github.com/google-deepmind/formal-conjectures/pull/8670) by wiseguy325 |
| 234 | [`OeisA229232.conjecture_4`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/229232.lean#L104) | Verified proof | [#9340](https://github.com/google-deepmind/formal-conjectures/pull/9340) by miraleung |
| 235 | [`OeisA229232.conjecture_5`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/229232.lean#L119) | Verified proof | [#9340](https://github.com/google-deepmind/formal-conjectures/pull/9340) by miraleung |
| 275 | [`OeisA234360.conjecture_1`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/234360.lean#L64) | Verified refutation | [#8359](https://github.com/google-deepmind/formal-conjectures/pull/8359) by DevSingh05 |
| 276 | [`OeisA234360.conjecture_3`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/234360.lean#L87) | [Verified refutation](replay/Row276.md) | [#8359](https://github.com/google-deepmind/formal-conjectures/pull/8359) by DevSingh05 |
| 277 | [`OeisA234360.conjecture_4`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/234360.lean#L95) | Verified refutation | [#8359](https://github.com/google-deepmind/formal-conjectures/pull/8359) by DevSingh05 |
| 326 | [`OeisA248123.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/248123.lean#L70) | Verified proof | [#8212](https://github.com/google-deepmind/formal-conjectures/pull/8212) by laughingbear |
| 330 | [`OeisA251758.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/251758.lean#L71) | Verified proof | [#8297](https://github.com/google-deepmind/formal-conjectures/pull/8297) by pablodrake |
| 343 | [`OeisA261876.conjecture_3`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/261876.lean#L104) | Verified refutation | [#8070](https://github.com/google-deepmind/formal-conjectures/pull/8070) by samuelburbulla |
| 368 | [`OeisA331631.conjecture`](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/OEIS/331631.lean#L255) | Verified proof | [#8625](https://github.com/google-deepmind/formal-conjectures/pull/8625) by wiseguy325 · [#9282](https://github.com/google-deepmind/formal-conjectures/pull/9282) by 0x-Apollyon |

## Scope notes

Row 118 is the pointwise claim for every natural number. PR #7725 discusses that exact form. [#9576](https://github.com/google-deepmind/formal-conjectures/pull/9576) instead addresses the already solved asymptotic statement. The row 133 proposal [#8208](https://github.com/google-deepmind/formal-conjectures/pull/8208) presents a conditional argument. Our [row 133 replay](replay/results.tsv) checks a separate source against the original unconditional type.

The files below are attributed to their original contributors. They are the three remaining proofs for which we could not find a matching proposal. Each link points to the exact file accepted by the project replay.

- Row 92 · [`OeisA100800.conjecture`](https://github.com/lefttosolve2/open-math-agents/blob/80923aae55844ff7b63c78eaec6ea74f63ca0f70/proofs/OeisA100800.conjecture.lean) by waspflannel · verified proof
- Row 123 · [`OeisA113258.conjecture`](https://github.com/lefttosolve2/open-math-agents/blob/80923aae55844ff7b63c78eaec6ea74f63ca0f70/proofs/OeisA113258.conjecture.lean) by WillyNilsson · verified refutation
- Row 153 · [`OeisA160324.conjecture5`](https://github.com/lefttosolve2/open-math-agents/blob/80923aae55844ff7b63c78eaec6ea74f63ca0f70/proofs/OeisA160324.conjecture5.lean) by cjchaffin · verified refutation

## Batch 66–70 (16 December 2026)

[Research and exact experiments](research/2026-12-16-batch-066-070.md). No PR created; no new CI run claimed. All five original declarations are open on upstream main; title/body searches by IDs 72200, 76495, 77408, 78680, 78729 returned no PR matches. Results are partial, Lean/Lake unavailable locally, and upstream already contains the length-four test for A078729. The contribution, proof, agent and Mathlib AI rules were checked; no Palomar link or unverified proof claim submitted. The earlier 28 replays and proposals above remain unchanged.

## Batch 71–75 (16 December 2026)

[Research and exact experiments](research/2026-12-16-batch-071-075.md). Prior certified replays for rows 71–73 retained with original credits: draonbioetl (71–72), eliayousf (73), run [49479976260](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49479976260). Existing proposals [#8761](https://github.com/google-deepmind/formal-conjectures/pull/8761) and [#8790](https://github.com/google-deepmind/formal-conjectures/pull/8790) verified open and unmerged, not duplicated. Rows 74–75 remain open on main; searches by ID found no matching PR. Both have partial results only. No new upstream PR and no new CI run, Lean/Lake unavailable locally. Contribution/proof/AI policy checked, including the human-written PR description requirement. Cumulative 28 certified replay entries unchanged.

## Batch 76–80 (16 December 2026)

[Research and reproducible experiments](research/2026-12-16-batch-076-080.md). No new PR or CI run. Current upstream declarations checked: all five goals remain open; the A087207 prime-power variant is already present. ID searches did not identify a matching PR; issue [#10562](https://github.com/google-deepmind/formal-conjectures/issues/10562) surfaced for A086766. All new results are partial. Lean/Lake absent locally; no new Palomar entry or verified full proof. The current contribution, proof, agent and Mathlib AI policies were reviewed, including the human-written PR description rule. Existing 28 replay entries and prior submissions remain unchanged.

## Batch 81–85 (16 December 2026)

[Research and exact experiments](research/2026-12-16-batch-081-085.md). No new PR or CI run. Row 81 has a complete written reduction using the externally reported and independently kernel-checked four-exponentials result (OpenAI December 12 release; [Sutherland verification](https://math.mit.edu/~drew/schanuel/index.html#fourexponentials)); the exact OEIS Lean bridge and Palomar/attribution review are pending. ID search found #5747 closed (statement correction). Rows 82–83: no matching PR found, partial only. Row 84: prior external proof by VinnyMo and existing [#8626](https://github.com/google-deepmind/formal-conjectures/pull/8626) by wiseguy325, open and unmerged, not duplicated; prior replay run [49481329424](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49481329424). Row 85: partial only. Lean/Lake absent locally; current contribution, proof, agent and Mathlib AI rules checked. Human-authored PR description and supervision required. Existing 28 replay entries and prior submissions retained.

## Batch 86–90 (16 December 2026)

[Research and exact experiments](research/2026-12-16-batch-086-090.md). All five current upstream declarations remain open; searches for 92243, 93818, 96535 found only existing PR [#8626](https://github.com/google-deepmind/formal-conjectures/pull/8626) for the different, previously certified row 84. No duplicate or premature upstream PR; no new CI run or Palomar claim. The five results are partial. Lean/Lake absent locally; upstream contribution, proof, agent, OEIS and Mathlib AI rules checked. The external bounded reduction for row 90 is attributed to eltociear and not independently replayed. Prior 28 certified replay entries and submission records remain intact.

## Batch 91–95 (16 December 2026)

[Research and exact experiments](research/2026-12-16-batch-091-095.md). All five current upstream goals remain research-open; row 92 has a previously certified third-party proof by waspflannel ([original PR #21453](https://github.com/lefttosolve2/open-math-agents/pull/21453), historical [replay run 49479976260](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49479976260)). No matching upstream PR by ID search, no Palomar entry verified, and human supervision/attribution review required. Row 94 has closed unmerged partial PR [#10235](https://github.com/google-deepmind/formal-conjectures/pull/10235) and open semantic-correction PR [#10619](https://github.com/google-deepmind/formal-conjectures/pull/10619). Other new advances are partial. No new upstream PR or CI run initiated. Current contribution, agent, proof, OEIS and Mathlib AI rules checked; no local Lean/Lake. Prior 28 certified replay entries retained.

## Focused pilot, batch 1 (16 December 2026)

[Report](research/2026-12-16-pilot-01.md). Rows 27–28, A034693: previous external refutation/proof with standard historical axiom logs, current upstream target types still open and unchanged. [CI replay 49867293246](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/49867293246) completed; both exact-type wrappers passed in Lean 4.33.1 with the three standard axioms. The total is 30/371 exact replays. Existing [#10270](https://github.com/google-deepmind/formal-conjectures/pull/10270) is the distinct least-prime equivalence; no matching PR resolving the two asymptotic targets found. No new PR (no verified Palomar link; human-review requirements not established); no upstream CI claimed. Original attributions and existing records preserved.

## Focused pilot, batch 2 (17 December 2026)

[Report](research/2026-12-17-pilot-02.md). A034693 rows 27–28 remain certified; no matching Palomar entry confirmed. Upstream proof and contribution rules rechecked. No new PR or CI run; authenticated registry submission and human review remain blockers. Rows 81 and 104 do not yet have complete formal proofs. No duplicate or premature PR opened.

## A034693 upstream draft attempt (17 December 2026)

Prepared a documentation-only branch from upstream main at c11508210912a7984671a77979dfd16aa72e4648: [compare](https://github.com/google-deepmind/formal-conjectures/compare/main...AItoBit:oeis-a034693-certified-results-draft), commit [24974ea](https://github.com/AItoBit/formal-conjectures/commit/24974eaf6270889e9da0c22a5dbe78b5649c8d11). Both verified results are referenced; no declaration/category changes or invented Palomar link. The attempt to open an upstream draft PR returned HTTP 403 (Resource not accessible by integration). No PR number exists and no upstream CI run is claimed. Palomar registration and human review remain pending.

## 20 December 2026

[PR #10692](https://github.com/google-deepmind/formal-conjectures/pull/10692) confirmed merged after the proof references were removed and the Ordowski/Greathouse attributions retained. This does not mark the two statements research solved. Their separate exact-type Lean CI remains valid. [Row 96 report](research/2026-12-20-a103662-suffix-obstruction.md) is partial and no new upstream PR or CI was initiated. Bounded Palomar searches produced no indexed matching entries for A034693, A100800, A113258 or A160324; registry and human-review gates remain. No duplicate submitted.

## 20 December 2026 — A007406

[Research and arithmetic certificate](research/2026-12-20-a007406-padic-tree.md) (row 19). No new upstream PR or CI run: the unrestricted conjecture remains open and the written/finite certificate has not been replayed in Lean. Search found closed correction #4417, not a resolution of the current target. Preserve existing entries and all prior certifications.

## 20 December 2026 — A217785 conjecture 3

[External proof integration](research/2026-12-20-a217785-external-proof.md), row 196. [Independent replay](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50605230011) in progress. Prior #9235 concerns the distinct conjecture_4 if-direction; no exact conjecture_3 PR found in bounded search. No new upstream PR opened, pending exact compilation, axiom audit and submission/attribution review. No upstream CI claimed. TheSil credited for the external proof.

## Immediate continuation, 20 December 2026

[First CI run 50605230011](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50605230011) built the complete external Proof module successfully (8707 jobs, 104 seconds for Proof). Both external irreducibility theorems reported only propext, Classical.choice and Quot.sound. Bridge.lean failed in three places: coefficient of finite sum, reflexive cast equality, and nonzero constant coefficient. The resulting exact_row196 axiom report included sorryAx and was rejected. [Correction 3b2af7d](https://github.com/AItoBit/OEIS-enunciados-abiertos/commit/3b2af7d6b29d5d6c2e573983c8d363887fac33c3) addresses the three actual errors using explicit finite-sum reasoning, reflexivity and positivity. [Second CI run 50607999605](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50607999605) is queued at inspection. No successful exact bridge audit is claimed yet. Equipo IA 100 group 09 loaded; virtual checks 86, 88, 89 applied to the exact type, failed lemmas and actual axiom output. Current upstream PROOFS.md was checked again. No new PR; exact certification remains pending. Total stays 30/371. The campaign was resumed on a six-hour cadence at the user's request.

## 20 December 2026 — exact replay reconciliation and rows 97–98

[Row 196 CI 50607999605](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50607999605/job/156157653713) succeeded; the exact target and TheSil's underlying theorem both report only the standard axioms. [Independent evidence](replay/independent-exact.json) and main ledger reconciled; total 31/371. No new PR: bounded searches did not confirm a matching Palomar entry or exact existing upstream conjecture_3 PR; third-party attribution, human review and the appropriate publication route are unresolved. The current upstream AGENTS/PROOFS/CONTRIBUTING rules were checked, including the status-only distinction and pending registry submission rule. [Rows 97–98 report](research/2026-12-20-batch-097-098.md) contains partial results, including [CI 50622390850](https://github.com/AItoBit/OEIS-enunciados-abiertos/actions/runs/50622390850) for the row-98 endpoint lemma only. No upstream CI claimed. Preserve previous records.

## 20 December 2026 — A255916

[Local universality research](research/2026-12-20-a255916-local-universality.md), rows 334–335. Existing [issue #9678](https://github.com/google-deepmind/formal-conjectures/issues/9678) credits the finite-search candidates to LautaroPetaccio, with independent finite checks by viftode4. The new local argument is not global universality or a kernel-verified result. No new PR or CI run; no duplicate issue created. Count remains 31/371.

## 20 December 2026 — complete publication audit of 31 certified declarations

All 31 certified rows were compared against the existing submission ledger. Twenty related PRs covering 25 rows are open and unmerged at inspection: #7982, #8674, #8761, #8790, #8626, #8718, #7725, #8071, #8208, #10563, #8673, #8760, #8670, #9340, #8359, #8212, #8297, #8070, #8625, #9282. In particular #8208 is a conditional proposal, not itself the independent unconditional certification. No duplicates created. #10692 is merged but contains only the attribution changes, not the status changes for rows 27–28.

The remaining six certified declarations have five separate status-only branches on AItoBit/formal-conjectures, based on upstream ecc6eb8fff91580c0a16ad135adae1d1323b2c35. Frozen and current target signatures were compared; definition changes were absent, and intervening file differences were limited to attribution/test/API proof changes. Each diff changes only its intended module, preserves original proof credits, and records the true proposition (negates the whole original proposition for refutations). No new proof is claimed from an upstream placeholder.

| Rows | OEIS | Branch | Commit |
|---|---|---|---|
| 27–28 | A034693 | [compare](https://github.com/google-deepmind/formal-conjectures/compare/main...AItoBit:oeis-34693-asymptotic-status?expand=1) | 593cdb5129db3fd78422aaabf2bb1cdc378439e8 |
| 92 | A100800 | [compare](https://github.com/google-deepmind/formal-conjectures/compare/main...AItoBit:oeis-100800-verified-status?expand=1) | 5a744d8c374e31583e0f65d200502236d69a2009 |
| 123 | A113258 | [compare](https://github.com/google-deepmind/formal-conjectures/compare/main...AItoBit:oeis-113258-verified-refutation-status?expand=1) | 2719d26852dab3f1ce6987bd4ca5a6a42ff39e6a |
| 153 | A160324 | [compare](https://github.com/google-deepmind/formal-conjectures/compare/main...AItoBit:oeis-160324-verified-refutation-status?expand=1) | 8d8c181ca6db6250fe8c9d551e58e318b735094c |
| 196 | A217785 | [compare](https://github.com/google-deepmind/formal-conjectures/compare/main...AItoBit:oeis-217785-irreducibility-status?expand=1) | 524546fd4505689095d754b455566a023e34ca93 |

The current upstream PROOFS/AGENTS/CONTRIBUTING policies permit status-only changes without Palomar links; no fictitious registry IDs or linter bypasses were added. A draft PR creation attempt for A217785 returned HTTP 403 (Resource not accessible by integration). Since this is the same upstream permission blocker, no redundant failed requests were made for the other four branches. No new upstream PR number or CI run exists. Branches remain ready for human review, a human-written description, and upstream module build validation; independent replay evidence remains in the ledger. Original authors retain proof credit. No partial or unverified statement was submitted.

## 20 December 2026 — rows 99–101

[Research report](research/2026-12-20-batch-099-101.md). Rows 99–100: exact finite partition of starts 1..10000, 38 distinct exit classes through cutoff 10^18, matching existing conjectural A105233; T. D. Noe's five-orbit report through 10^30 is stronger than our local five-orbit cutoff. Row 101: written proof of zero lower asymptotic density of square indices; infinitude remains open. Existing #8312 addresses the separate three-square conjecture. No new complete solution, no new upstream PR or CI, no new Palomar claim. Prior CI 50607999605 and 50622390850 both checked completed/success. Lean/Lake absent locally; current contribution policies checked. Prior submission records preserved. Next sequential row 102; 31/371 complete.

## 20 December 2026 — rows 102–103

[Partial research report](research/2026-12-20-batch-102-103.md) and executable arithmetic certificates published in the campaign repository. Neither exact original target is completely solved; no upstream PR or CI claimed. A105751 still requires a cancellation upper bound and eventual nonvanishing, and A107247 still requires the next prime value. Existing certifications and PR records retained.
