I have what I need. Research complete — 10 artifacts directly inspected, 1 inaccessible, plus discovery-level candidates.

---

`CONTEXT_SHA256 dcb415b61be7689c4a7e65369b655aa445f0fd32f2547ff14db12005e7ce12e1`

# Hostile Review Dossier — Agent-NextGen SDLC

**Reviewer lens:** scholarly argumentation, requirements engineering, formal methods, source attribution, opponent-corpus validity
**Snapshot reviewed:** `d8eb888` (working tree, branch `battle-redo/claude`), all 13 files
**Review date:** 2026-07-30
**Inspection method:** original artifacts fetched at pinned commits/URLs. Search-result synthesis is labelled DISCOVERY ONLY and is never used as claim support.

---

## A. Verdict

**`STOP` for scholarly or preprint release. `PROCEED WITH MAJOR REVISION` as internal working drafts.**

This repository is, on process discipline, better than most published preprints in this area. It blocks AF-S11 rather than laundering it (`source-pinpoint-register.md:100-102`), preserves a failed OpenAlex retrieval as a non-evidence record (`README.md:365`), maintains explicit failed-claim tables (`claim-source-map-agent-first.md:51-59`), and refuses to invent numerical margins (`preregistration-evaluation-protocol.md:166`). Credit where due: that is real epistemic hygiene, and my review is harder to write because of it.

It nonetheless fails release on five independent grounds, three of which are specific to my lens:

1. **A verified citation failure in Paper I.** `papers/agent-first-human-second.md:60` asserts, under an `EVIDENCE` label, a "16 hours" claim attributed to METR's dated Time Horizon 1.1 blog post. I fetched that post twice with different prompts; the claim is **not on it**. The sentence "Measurements above 16 hrs are unreliable with our current task suite" is on `metr.org/time-horizons/`, a **live dashboard last updated 2026-05-08**. The repository's own controls (`source-pinpoint-register.md:74`, `validation-report.md`) *correctly identify this claim as a dynamic live-page statement excluded from release-stable evidence* — and the paper uses it anyway, pointed at the wrong artifact. This is precisely the failure `README.md` §Citation standard and `evidence-admissibility-ledger.md` §III exist to prevent.

2. **Paper II's opponent corpus contains zero peer-reviewed proponents.** Verified: DC-S2 is a commercial vendor's product documentation, DC-S3 is a personal engineering blog, DC-S4 is an unreviewed preprint "Submitted to AIWare 2026" that *taxonomises rather than advocates*, DC-S1 is vendor tool documentation, DC-S5 is a 2014 standards guide I could not extract. A paper subtitled "An Academic Critique" whose opponent has no academic representative is critiquing a vendor movement in scholarly dress.

3. **A steelman category error.** Paper II §4 "The strongest case for specification" is built entirely from requirements engineering and formal methods (`beyond-the-specification.md:74-82`) — the very traditions the paper says at `:23` and `:198` it is *not* attacking. The actual target is steelmanned only with vendor docs. The real scholarly strongest case — model-driven engineering with empirical outcome data, and correct-by-construction industrial deployment — is absent.

4. **The single most important disconfirming source is missing**, and it comes from an organisation the repository already cites: METR's own randomized trial (Becker et al., arXiv:2507.09089) found experienced developers **19% slower** with AI while estimating they were **20% faster**. Paper I §4.2 cites only Peng et al.'s +55.8%.

5. **The repository has silently dropped its own central autonomy construct.** `README.md:64` mandates that "Each paper must define the autonomy, authority, supervision, persistence, and escalation properties it assigns to" L5 and partial-L6. **Neither paper contains the strings "L5" or "L6" at all.** The only occurrences repository-wide are in three *prohibited-claim* lists. The user's motivating model — symbiotic teaming, calibrated trust, co-adaptation, shared state — has **zero occurrences** in any paper or research file.

Point 5 is the finding I would press hardest in a viva. The papers are defensible, careful, well-hedged documents about *bounded delegation with human authority*. That is not the same thesis as agent-first L5/partial-L6 symbiotic teaming. The repository has not defended its thesis; it has substituted a more modest one and left the ambitious one in the README.

---

## B. Top release-blocking findings

Ordered by release severity.

| # | Severity | Finding | Exact location | Status |
|---|---|---|---|---|
| **B1** | **BLOCKER** | `EVIDENCE`-labelled claim cites an artifact that does not contain it. "16 hours" is on the live `metr.org/time-horizons/` dashboard (updated 2026-05-08), not the TH1.1 blog. Compounded: the repo's own register excludes this claim from release-stable evidence. | `papers/agent-first-human-second.md:60`; contradicts `research/source-pinpoint-register.md:74` | **VERIFIED** (2 independent fetches of blog = absent; 1 fetch of dashboard = present verbatim) |
| **B2** | **BLOCKER** | Repository's central construct undefined. README mandates papers define L5/partial-L6; neither paper mentions them. User's symbiotic-teaming premises appear nowhere. | `README.md:64`, `:94`, `:104`; absent from both papers | **VERIFIED** (grep, 0 hits in `papers/`) |
| **B3** | **BLOCKER** | Opponent corpus has no peer-reviewed proponent; 3 of 5 entries are commercial/practitioner artifacts. Paper is subtitled "An Academic Critique." | `research/complete-spec-doctrine-corpus.md:22-26`; `papers/beyond-the-specification.md:3` | **VERIFIED** (Tessl vendor-promotional and Allegro personal-blog status confirmed by direct fetch) |
| **B4** | **BLOCKER** | Steelman category error: §4 steelmans RE + formal methods, which the paper disclaims as targets; the actual target gets no scholarly steelman. Violates `README.md` research principle 6. | `papers/beyond-the-specification.md:70-84` vs `:23`, `:198` | **CONFIRMED by internal reading** |
| **B5** | **BLOCKER** | Strongest disconfirming RCT omitted while the same organisation's optimistic work is cited. Violates `README.md` principle 10 and contribution rule 7. | `papers/agent-first-human-second.md:66-70`; cf. `:60` citing METR | **VERIFIED** (arXiv:2507.09089 inspected) |
| **B6** | **BLOCKER** | README thesis remains an unlabelled forecast after both review controls ordered it recast. Papers were repaired; the public-facing README was not. | `README.md:28` vs `research/adversarial-review-notes.md:7`, `research/preliminary-evidence-audit.md` | **VERIFIED** |
| **B7** | HIGH | Paper II's central construct "completeness" declared un-operationalisable while the field's standard formalisation (Zave–Jackson `S ∧ W ⊨ R`) is uncited. | `papers/beyond-the-specification.md:64` | Gap confirmed; source DISCOVERY ONLY |
| **B8** | HIGH | Corpus's own exclusion rule disqualifies Piskala as a proponent; paper treats Piskala as one. | `research/complete-spec-doctrine-corpus.md:48` vs `papers/beyond-the-specification.md:33` | **VERIFIED** (arXiv abstract: taxonomy + "when simpler approaches suffice") |
| **B9** | HIGH | Negative existential ("corpus does not establish a representative modern school…") inferred from a self-declared purposive n=5. Sampling design cannot license the claim. | `papers/beyond-the-specification.md:19`, `:39`; `research/complete-spec-doctrine-corpus.md:36` | **CONFIRMED by internal reading** |
| **B10** | HIGH | Benchmark contamination unaddressed: SWE-bench solution leakage and weak tests revise SWE-agent+GPT-4 from 12.47% toward ~3.97%. The 12.47% figure is used in three places without this caveat. | `papers/agent-first-human-second.md:23`, `:58`; `research/source-pinpoint-register.md:52` | Gap confirmed; source DISCOVERY ONLY |
| **B11** | HIGH | Governance domains the brief requires are absent from both papers: environmental cost, deskilling, affected publics, contestability (0 occurrences); labor and privacy appear once each as list items. | `papers/` — grep verified | **VERIFIED** |
| **B12** | HIGH | Novelty-vs-relabeling conceded but never argued; falsification deferred to a study with no frozen thresholds. The constructive contribution currently rests on nothing. | `papers/agent-first-human-second.md:106`; `papers/beyond-the-specification.md:194`, `:211` | **CONFIRMED** |
| **B13** | MED-HIGH | "Independent assurance" defined by its intended effect ("separated enough … to reduce common-mode failure") — circular, untestable as written. | `papers/agent-first-human-second.md:52` | **CONFIRMED** |
| **B14** | MED-HIGH | Protocol invents three 50% thresholds to define the treatment while declaring it does not invent numerical thresholds, and without the Authority/rationale it demands of every other margin. | `research/preregistration-evaluation-protocol.md:49` vs `:92-100`, `:166` | **VERIFIED** |
| **B15** | MEDIUM | Immutability rule applied inconsistently: Paper II cites unversioned arXiv `abs/` URLs (resolve to latest) where Paper I and the register pin v3. | `papers/beyond-the-specification.md:110` vs `research/source-pinpoint-register.md:52`, `:60` | **VERIFIED** |
| **B16** | MEDIUM | Temporal staleness: capability framing is ~6 months old. METR dashboard now lists Claude Mythos Preview (added 2026-05-08); TH1.1 headline was Opus 4.5 at 320 min. Papers dated 2026-07-30. | `papers/agent-first-human-second.md:60` | **VERIFIED** |
| **B17** | MEDIUM | EU AI Act high-risk obligations become enforceable 2026-08-02 — three days after the draft date. Neither paper engages Arts. 12/14 despite the ledger flagging them. | `research/evidence-admissibility-ledger.md` §II.C vs `papers/` (0 mentions) | **VERIFIED** absence; legal date DISCOVERY ONLY |

---

## C. Thesis-by-thesis review and falsifier table

### C1. README master thesis

> `README.md:28` — "The next-generation SDLC will be agent-first and human-second in execution order, but not in moral or institutional authority."

**Assessment: unsupported and unlabelled.** No population, timeline, capability threshold, adoption mechanism, or comparative outcome. `README.md` §Epistemic labels states "Unlabeled factual claims may be challenged and should receive a label during review." This one was challenged — twice, by the repository's own controls (`adversarial-review-notes.md:7`: "Forecast presented as finding … Recast it as a conditional proposition") — and was not repaired, while both papers were. The README is the artifact a reader meets first and the one GitHub renders.

**Additional problem specific to my lens:** the thesis is *analytically* unfalsifiable as phrased. "Will be agent-first in execution order but not in institutional authority" has no failure condition, because any observed outcome — agents doing most execution, or not — can be re-described as a matter of degree without a threshold. Compare `README.md` principle 5: "A thesis that cannot lose is advocacy, not research."

### C2. Paper I central proposition

> `papers/agent-first-human-second.md:19` — `FRONTIER PROPOSITION`, agents "may perform most bounded technical execution" where thresholds are met.

**Assessment: well-labelled, correctly hedged, and largely vacuous as stated.** The proposition is conditioned on "explicit capability, security, and assurance thresholds" that are nowhere specified — the protocol deliberately leaves them blank (`preregistration-evaluation-protocol.md:92-100`). A conditional whose antecedent is undefined asserts nothing testable. This is defensible for a working draft and *not* defensible in an abstract that presents it as the paper's contribution.

**The deeper problem is scope substitution.** "Bounded technical execution" (`:19`, `:40`) is a materially weaker claim than the README's "agent teams translate that intent into architectures, plans, software, tests, deployments, security controls, and operational responses" (`README.md`, §Thesis item 2), and weaker still than the user's L5/partial-L6 symbiotic teaming. Paper I:132 explicitly withdraws the architecture claim ("architecture and product decisions may lack a simple safe fallback"). The paper is now defending bounded delegation. Nothing wrong with that thesis — but it is not the repository's thesis, and the mismatch is undeclared.

### C3. Paper II central critique

> `papers/beyond-the-specification.md:35` — `INFORMED HYPOTHESIS`, prior completeness "may become a bottleneck or source of false confidence."

**Assessment: the hypothesis is sound; its target is not established; its steelman is misdirected.**

The argumentative chain is: (i) requirements knowledge is tacit/evolutionary [BS-S8–S12, well-sourced]; (ii) explicit artifacts have real value [BS-S1–S7, well-sourced]; (iii) bounded agents revise via feedback [BS-S13–S15, well-sourced]; (iv) *therefore* human specification maintenance may bottleneck agent teams. The map itself concedes at `claim-source-map-beyond-specification.md` §Argument bridge that "Steps 4 and 5 are not directly demonstrated by steps 1–3." That concession is honest and correct — and it means the paper's title claim rests on an inference the paper's own map marks as unsupported.

Worse for validity: premises (i) and (ii) are drawn from *the same sources* (Parnas & Clements supplies both BS-S2 and BS-S8; Nuseibeh & Easterbrook supplies both BS-S1 and BS-S9). Using one source as both the steelman *for* specification and the evidence *against* prior completeness is not itself illegitimate — Parnas and Clements genuinely argue both — but it reveals that the paper's opponent and its allies are the same literature. The actual opponent (vendor SDD tooling) contributes no evidence at all, only doctrine.

### C4. Falsifier table

The papers state falsifiers (AF1–AF6, BS1–BS6). Below I assess whether each can actually fire, and add the falsifiers I think are missing.

| ID | Stated falsifier | Can it fire as written? | My assessment |
|---|---|---|---|
| AF1 | Continuous approval yields lower risk-adjusted loss (`agent-first-human-second.md:162`) | **No** — "risk-adjusted loss" and "prohibitive latency" both undefined; margins blank | Needs `δ` and a loss function before it is a falsifier rather than a topic |
| AF2 | Traceability links don't beat simpler controls (`:163`) | **Partially** — drift recall/precision are defined in protocol §6 | Closest to operational. Retain. |
| AF3 | Comprehension stable as duration/size increase (`:164`) | **Partially** — awareness instrument is "pilot/freeze," i.e. does not yet exist | Blocked on instrument validity, not design |
| AF4 | Scalar controls match with less complexity (`:165`) | **No** — "complexity" unmeasured | Add a declared complexity metric or delete |
| AF5 | Gains vanish at equal compute (`:166`) | **Yes** — equal-compute control is specified in protocol §5 | Strongest stated falsifier in the repo |
| AF6 | Matched agent-first worse on any protected outcome (`:167`) | **Yes in structure**, no in practice — intersection–union gate is correct methodology but every margin `M` is blank | Structurally excellent, currently inert |
| BS1 | Verified completeness consistently improves outcomes (`beyond-the-specification.md:204`) | **No** — `C = Σ w_k C_k` has unfrozen weights set by "domain authorities" post hoc-able | Weight-setting must precede outcome knowledge; protocol §4 says so but no mechanism enforces it |
| BS2 | Discoveries mostly foreseeable omissions (`:205`) | **Yes** — blinded classification with inter-rater agreement is specified | Good. The strongest falsifier in Paper II. |
| BS3 | Spec-centric teams sustain parallelism at stable effort (`:206`) | **Yes** — `HE` slope is defined | Retain |
| BS4 | Runtime evidence adds little after controlling for spec quality (`:207`) | **Partially** — "spec quality" = BS1's unfrozen `C` | Inherits BS1's defect |
| BS5 | Layered model increases drift/cost/recovery time (`:208`) | **Yes** — plus a distinctiveness test | Best-constructed falsifier in the repository |
| BS6 | High-assurance boundary (`:209`) | **No** — "less effort" undefined; and no high-assurance domain is actually studied | Currently rhetorical |

**Missing falsifiers I would require before release:**

| New ID | Thesis it targets | Proposed falsifier |
|---|---|---|
| **AF7** | Paper I §5 authority decomposition | The seven-way decomposition is falsified if practitioners cannot reliably classify real actions into the seven authorities. Require inter-rater κ ≥ a frozen value on a corpus of real change events *before* the decomposition is used as a design claim. Currently the table at `:82-90` is asserted, never tested for classifiability. |
| **AF8** | Paper I:52 independent assurance | Falsified if the registered separation vector fails to predict measured common-mode error rate. Without this, "independence" is unfalsifiable by construction. |
| **BS7** | Paper II opponent existence | Falsified if a systematic search of peer-reviewed venues (ICSE/FSE/RE/TOSEM/TSE, 2023–2026) yields no source endorsing specification-as-primary-controller for agent teams. **If nobody holds the position, the critique has no target and the paper should be reframed as a design argument, not a critique.** This is the falsifier the paper most needs and most lacks. |
| **BS8** | Paper II novelty | Falsified if the layered model's eight elements (`:150-157`) can each be mapped to a pre-2020 published practice. My preliminary mapping suggests at least six can be. |

---

## D. Missing and contrary literature ledger

### D.1 Source ledger — this review's own evidence

Inspection status is reported strictly. `DIRECT` means I fetched the original artifact at the stated URL this session (extraction is tool-mediated; for the critical B1 finding I triangulated across three artifacts). `DISCOVERY` means search-level identification only — per `USER-BRIEF.md`, these are candidates, **not** claim support.

| # | Title | Author / Org | Date | DOI / stable URL | Type | Exact claim it supports here | Inspection | Transfer caveat |
|---|---|---|---|---|---|---|---|---|
| 1 | Task-Completion Time Horizons of Frontier AI Models | METR | live; "LAST UPDATED May 8, 2026" | `https://metr.org/time-horizons/` | Live dashboard | Contains verbatim "Measurements above 16 hrs are unreliable with our current task suite" | **DIRECT** | Dynamic page; content changes. Cannot be cited as stable evidence — which is the point. |
| 2 | Time Horizon 1.1 | METR | 2026-01-29 | `https://metr.org/blog/2026-1-29-time-horizon-1-1/` | Dated blog | Does **not** contain the 16-hour claim; headline Opus 4.5 = 320 min (CI 170–729); 228 tasks; human baselines for only 5 of 31 long (8h+) tasks | **DIRECT ×2** | Two fetches, different prompts, both NOT PRESENT. |
| 3 | Clarifying limitations of time horizon | Thomas Kwa / METR | 2026-01-22 | `https://metr.org/notes/2026-01-22-time-horizon-limitations/` | Dated note | "Time horizon is not the length of time AIs can work independently"; it is serial human labour replaceable at 50% success | **DIRECT** | Dated and citable — a better source than what Paper I currently uses. |
| 4 | Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity | Becker, Rush, Barnes, Rein (METR) | 2025-07-12 (rev. 07-25) | arXiv:2507.09089 | Preprint, RCT | 16 devs, 246 tasks; AI **increases** completion time 19%; participants estimated 20% *speedup*; pre-forecasts 24%; economists 39%, ML experts 38% | **DIRECT** | Preprint. Mature OSS repos, expert devs, early-2025 tools. METR labels it historical. Do **not** generalise to greenfield or to 2026 agents. |
| 5 | Specification-Driven Development (`spec-driven.md`) | GitHub / Spec Kit | commit `09b99f35`, 2026-07-29 | raw.githubusercontent.com @commit | First-party vendor doc | Contains **both** "Specifications must be precise, complete, and unambiguous enough to generate working systems" **and** "stable enough, but they do not have to be 'complete.'" Also "code serves specifications"; spec is "primary artifact" | **DIRECT** | Vendor tool documentation. Not outcome evidence, not a scholarly position. |
| 6 | Spec-Driven Development Tile — `rules/spec-before-code.md` | Tessl | commit `b8fdff70` | raw.githubusercontent.com @commit | Commercial vendor rule | "Never begin implementation without an approved spec"; requires explicit stakeholder approval; exempts trivial changes and emergency hotfixes (retroactive spec) | **DIRECT** | Commercial vendor product rule. |
| 7 | Spec-Driven Development Tile — README | Tessl | commit `b8fdff70` | raw.githubusercontent.com @commit | Commercial vendor doc | Contains "Confirm requirements are complete" in the approval phase; "Update specs with any discovered requirements" in review; ~286 lines; confirmed vendor-promotional (registry/CLI/Discord) | **DIRECT** | Same. |
| 8 | Spec-Driven Development — best practices (so far) | Konrad Piechna / Allegro | 2026-06-08, commit `34ca6821` | raw.githubusercontent.com @commit | Personal engineering blog | "the specification is the single source of truth"; "a complete picture of the desired system"; **also** "there's no such thing as a 'perfect specification'" and "Spec-as-source … we're not quite there yet" | **DIRECT** | Individual practitioner reflection. Not peer-reviewed, not outcome-evaluated. |
| 9 | Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants | Deepak Babu Piskala | 2026-01-30 | arXiv:2602.00180v1 | Unreviewed preprint | Names three levels "spec-first, spec-anchored, and spec-as-source"; provides "a decision framework helping practitioners determine when SDD provides value and when simpler approaches suffice"; comments: "Submitted to AIWare 2026. 8 pages" | **DIRECT** | **Taxonomy with conditional applicability — not advocacy.** Undermines its classification as a proponent. |
| 10 | MDA Guide rev. 2.0 (`ormsc/2014-06-01`) | Object Management Group | 2014-06 | `omg.org/cgi-bin/doc?ormsc/14-06-01.pdf` | Standards guide | — | **INACCESSIBLE THIS SESSION** — PDF text extraction returned corrupted binary; no page or quotation independently confirmed | The repository's DC-S5 pinpoints remain **unverified by this review**. Not an accusation of error; a statement of what I could not check. |
| 11 | Four Dark Corners of Requirements Engineering | Zave & Jackson | 1997 | `10.1145/237432.237434` | Peer-reviewed, TOSEM 6(1):1–30 | Formal R/S/W separation; requirements are states of the environment | **DISCOVERY** | Candidate only. Must be read before citation. |
| 12 | Programming as Theory Building | Peter Naur | 1985 | Microprocessing & Microprogramming 15(5) | Peer-reviewed essay | Program theory is not reconstructible from documentation alone | **DISCOVERY** | Candidate only. |
| 13 | Seven Myths of Formal Methods | J. Anthony Hall | 1990 | `10.1109/52.57887` | Peer-reviewed, IEEE Software 7(5):11–19 | Bounds of formal methods; role of specification | **DISCOVERY** | Already a candidate at `adversarial-review-notes.md:53`; still unmapped. |
| 14 | SWE-Bench+: Enhanced Coding Benchmark for LLMs | Aleithan et al. | 2024 | arXiv:2410.06992 | Preprint | Solution leakage and weak tests; SWE-agent+GPT-4 revised 12.47% → ~3.97% | **DISCOVERY** | Preprint; figures must be read in original before use. |
| 15 | State of DevOps 2025 (Balancing AI tensions) | DORA / Google Cloud | 2025 | `dora.dev/insights/balancing-ai-tensions/` | Industry survey | AI adoption correlates with higher throughput **and** higher instability | **DISCOVERY** | Vendor-sponsored, cross-sectional, self-reported. Correlational only. |
| 16 | Meaningful Human Control over Autonomous Systems: A Philosophical Account | Santoni de Sio & van den Hoven | 2018 | `10.3389/frobt.2018.00015` | Peer-reviewed | Tracking and tracing conditions for meaningful human control | **DISCOVERY** | Origin in LAWS debate; transfer to SDLC is itself a hypothesis. |
| 17 | Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction | M. C. Elish | 2019 | `10.17351/ests2019.260` | Peer-reviewed, ESTS 5:40–60 | Responsibility misattributed to the nearest human with limited control | **DISCOVERY** | Candidate at `adversarial-review-notes.md:49`; concept used at `:18` without the source. |
| 18 | Accountability in a Computerized Society | Helen Nissenbaum | 1996 | `10.1007/BF02639315` | Peer-reviewed, Sci. Eng. Ethics 2:25–42 | Four accountability barriers incl. "many hands," "computer as scapegoat" | **DISCOVERY** | Absent from repository entirely. |
| 19 | Ironies of Automation | Lisanne Bainbridge | 1983 | `10.1016/0005-1098(83)90046-8` | Peer-reviewed, Automatica 19(6) | Automating routine work degrades the skills needed for rare interventions | **DISCOVERY** | Process control, not software. Transfer is a hypothesis. Candidate at `adversarial-review-notes.md:47`. |
| 20 | Complacency and Bias in Human Use of Automation | Parasuraman & Manzey | 2010 | `10.1177/0018720810376055` | Peer-reviewed, Human Factors 52(3):381–410 | Complacency arises under multi-task load; found in experts; **not** prevented by training or instructions | **DISCOVERY** | Not software engineering. Directly relevant to AF3 and to "meaningful human control." |
| 21 | The State of Practice in Model-Driven Engineering / MDE practices in industry | Whittle, Hutchinson, Rouncefield | 2011–2014 | ICSE'11 pp. 471–480; Sci. Comput. Program. 89:144–161 | Peer-reviewed empirical | Social/organisational factors dominate MDE success; evidence insufficient to generalise | **DISCOVERY** | **The missing empirical literature on spec-as-source outcomes.** |
| 22 | The First Twenty-Five Years of Industrial Use of the B-Method | Butler et al. | 2020 | FMICS 2020, `10.1007/978-3-030-58298-2_8` | Peer-reviewed | Paris Métro Line 14: ~110k lines B model → ~86k lines Ada; no post-proof functional defects reported | **DISCOVERY** | Railway signalling. Strong domain-bounded counterexample to the bottleneck thesis. |
| 23 | Energy and AI | International Energy Agency | 2025 | `iea.org/reports/energy-and-ai` | Intergovernmental report | Data-centre electricity ~485 TWh (2025) → ~950 TWh (2030); AI-focused demand to triple | **DISCOVERY** | Projection under stated scenarios, not measurement. Not per-task attribution. |
| 24 | White Paper on Limitations of Safety Assurance and Goal Structuring Notation | N. Leveson (MIT) | n.d. | `sunnyday.mit.edu/safety-assurance.pdf` | Working paper | Assurance arguments are subject to confirmation bias; structuring them can create false confidence | **DISCOVERY** | Not peer-reviewed. Directly targets the layered model's "independent gates." |
| 25 | AI Act Arts. 12, 14 | European Union | in force; high-risk obligations from 2026-08-02 | `artificialintelligenceact.eu/article/14/` | Law (secondary rendering) | Automatic logging; oversight proportionate to autonomy and context | **DISCOVERY** | Secondary rendering, not Official Journal text. Classification-dependent. |

**Count: 25 sources; 9 DIRECT-verified; 1 attempted-and-inaccessible; 15 discovery-level candidates.** Requirement of ≥15 verifiable sources met; requirement of ≥3 serious disconfirming sources met by #4, #14, #15, #21, #22, #24.

### D.2 Missing contrary literature — the disconfirming set

Three sources that a fair reviewer would call *serious* threats to the theses:

**D.2.1 — METR's own RCT (#4) directly contradicts Paper I §4.2's evidentiary balance.** Paper I:66 cites Peng et al. (+55.8% on a greenfield JS task). It does not cite the trial that measured a **19% slowdown on real tasks in mature repositories by experts** — the population and task class *closest to the papers' own subject matter*. The perception gap (20% believed speedup vs 19% measured slowdown) is additionally the sharpest available evidence for AF3 (situation awareness) and for the protocol's "meaningful human control" construct: it shows practitioners cannot self-report their own effectiveness. Omitting this while citing METR's time-horizon work at `:60` creates an appearance of selective use of a single organisation's output.

**D.2.2 — MDE empirical literature (#21) refutes "no verified primary source directly compares these operating models."** `beyond-the-specification.md:39` asserts exactly that. But specification-as-source has a fifteen-year empirical record under the name model-driven engineering — surveys, interview studies, and controlled maintainability comparisons. The claim as written is true only if "persistent, repository-scale agent teams" is read so narrowly that nothing could satisfy it, which makes it unfalsifiable rather than informative. Either engage MDE or narrow the sentence to say the *agent-team* comparison is missing while acknowledging the MDE evidence base exists.

**D.2.3 — B-method industrial record (#22) is the strongest counterexample to the bottleneck thesis.** Paper II §7 hypothesises that human specification maintenance bottlenecks throughput. Paris Métro Line 14 produced ~110,000 lines of formal model for ~86,000 lines of Ada with no post-proof functional defects reported in operation. That is the bottleneck thesis's *worst case* — enormous specification-to-code ratio — delivering the outcome the thesis says specification cannot deliver. Paper II's retention rule (`:163-173`) gestures at this ("compositional proof obligations," "consequence and irreversibility") but never confronts the concrete case. BS6 is currently rhetorical because no high-assurance case is actually analysed.

### D.3 Missing constitutive literature — by lane

| Lane | Missing work | Why it is constitutive, not optional |
|---|---|---|
| **What a specification *is*** | Zave & Jackson (1997); Jackson, *The World and the Machine* | `beyond-the-specification.md:64` says the thesis cannot be tested until completeness is operationalised. The operationalisation exists: a specification `S` is adequate iff `S ∧ W ⊨ R` given domain knowledge `W`. This reframes the entire paper: "completeness" is not a document property but an entailment property relative to `W`. **Every one of the paper's five completeness dimensions (B/I/E/D/T in protocol §4) is a proxy for something Zave–Jackson define exactly.** |
| **Documents vs understanding** | Naur (1985) | `beyond-the-specification.md:100-106` argues completeness relocates rather than resolves ambiguity, and labels it `INFORMED HYPOTHESIS` with no source. Naur is the canonical argument that theory is not reconstructible from documentation. Also the strongest *pre-existing* statement of the "living blueprint" idea — which is why its absence is convenient for the novelty claim. |
| **Formal methods bounds** | Hall (1990); Bowen & Hinchey (1995) | Paper II uses seL4 and TLA+ as its formal-methods steelman but never engages the literature on what formal methods *cannot* deliver. Hall's myths are the standard reference and were already flagged internally at `adversarial-review-notes.md:53`. |
| **Spec-as-source outcomes** | Whittle/Hutchinson MDE corpus | The only empirical evidence about the doctrine being critiqued. |
| **High-assurance counterexample** | Butler et al. (2020); Abrial's B lineage | Needed for BS6 to be more than a placeholder. |
| **Meaningful human control** | Santoni de Sio & van den Hoven (2018) | The protocol makes "meaningful human control" a *protected outcome* (`preregistration-evaluation-protocol.md:71`, `:82`) — a gate that can reject the whole thesis — while inventing its own definition. Using a term of art from an established literature as a decision-critical construct without engaging that literature is a source-attribution failure of the same species as B1. |
| **Automation complacency** | Parasuraman & Manzey (2010); Bainbridge (1983) | AF3 is a rediscovery of a 40-year-old finding. Parasuraman & Manzey's result that complacency is **not preventable by training or instruction** is directly adverse to Paper I:136-138's reliance on human exception-resolution and would sharpen AF3 from vague to pointed. |
| **Accountability** | Nissenbaum (1996); Elish (2019) | `agent-first-human-second.md:140` argues responsibility must not collapse onto a nominal approver — an unattributed restatement of Elish's moral crumple zone and Nissenbaum's many hands. |
| **Assurance-case critique** | Leveson (n.d.) | The layered model's "independent gates" (`beyond-the-specification.md:37`, `:154`) is an assurance-case architecture. The standing critique — that structured assurance arguments invite confirmation bias and manufacture false confidence — is the most direct attack on the proposal and is unaddressed. |
| **Environment / labour / publics** | IEA (2025); deskilling literature | Zero coverage. Required by `USER-BRIEF.md`. |

---

## E. Benchmark and methods audit

### E.1 What the repository gets right

Genuinely strong, and I want this on the record: `adversarial-review-notes.md:38-46` contains a benchmark-prohibition list better than most published work — no pass@k as reliability, no cross-scaffold comparison, no enterprise-autonomy inference, report severe tails not velocity. `claim-source-map-agent-first.md` correctly distinguishes 1.96% (Claude 2 + BM25) from 12.47% (SWE-agent + GPT-4 Turbo) as different systems rather than a progress curve. The METR horizon is correctly defined as human-task-duration, not agent wall-clock (`agent-first-human-second.md:60` first sentence) — and METR's own note (#3) confirms this reading verbatim.

### E.2 Construct validity — unaddressed

| Risk | Status | Detail |
|---|---|---|
| **Contamination / solution leakage** | **NOT ADDRESSED** | The 12.47% figure appears at `agent-first-human-second.md:23`, `:58`, and `source-pinpoint-register.md:52`. Aleithan et al. report that a large share of "resolved" instances involve solution text present in the issue, and that weak tests pass incorrect patches — revising this figure toward ~3.97%. If that holds, Paper I's headline capability anchor is overstated by roughly 3×. LiveCodeBench (AF-S3) is cited for contamination generally, but contamination of *SWE-bench specifically* is never raised. |
| **Weak oracles** | **PARTIALLY** | `adversarial-review-notes.md:39` says do not equate passing tests with semantic correctness. But the protocol's own primary outcome is "hidden independent oracle" (§6) without addressing whether such an oracle can be constructed for T2–T4 work. Paper II:8 argues conformance ≠ adequacy — and the protocol then adopts oracle conformance as its success measure. Unreconciled. |
| **Selection** | **NOT ADDRESSED** | SWE-bench draws from 12 popular Python repositories with good test coverage — a selected population. No paper passage notes that benchmark repositories are selected *for* the property (strong automated tests) that the agent-first architecture depends on. This is the central external-validity threat and it is invisible. |
| **Scaffold / tool budget** | **ADDRESSED WELL** | `adversarial-review-notes.md:40`; protocol §5 requires equal-compute controls for AF5. Best-handled risk in the repository. |
| **pass@k** | **ADDRESSED** | `adversarial-review-notes.md:41`. |
| **Hidden human labour** | **PARTIALLY** | Protocol §6 defines `IB` including evidence-review and recovery time. But hidden labour *inside benchmarks* — SWE-bench Verified's human annotation pass, HCAST baseliner time — is not discussed. METR TH1.1 states human baselines were measured for only **5 of 31** long tasks; the rest are *estimated*. A metric whose denominator is largely estimated deserves a caveat the papers do not give. |
| **Temporal instability** | **NOT ADDRESSED** | Verified: METR's dashboard moved from Opus 4.5 (TH1.1, Jan 2026) to Claude Mythos Preview (added 2026-05-08). The papers, dated 2026-07-30, cite the January state. More tellingly, METR's note (#3) gives Opus 4.5 ≈ 4h49m while TH1.1 gives 320 min (5h20m) — the *same model* measured differently one week apart. That instability is a first-class finding the papers should report and don't. |
| **Transfer to production** | **ADDRESSED WELL** | Repeatedly and correctly (`agent-first-human-second.md:23`, `:62`, `:156`). |

### E.3 Protocol-level methods findings

**E.3.1 — Invented thresholds where the protocol forbids them.** `preregistration-evaluation-protocol.md:49` defines the treatment by three 50% cutoffs (action units, choices, effort). `:166` states "Numerical universal thresholds are intentionally not invented." `:92-100` requires an "Authority/rationale" column for every margin. The 50% cutoffs have no authority, no rationale, and no sensitivity analysis — yet they determine whether an arm counts as agent-first at all. A treatment-definition threshold is *more* consequential than an outcome margin, not less.

**E.3.2 — Effort share is not a treatment property.** "Consume >50% of execution effort" (`:49`) mixes an intervention with an outcome: if agents are efficient, agent effort share *falls*, and a maximally successful agent-first system could fail its own fidelity check. This is a genuine construct-validity defect, not a quibble.

**E.3.3 — Completeness weights are elicitable post hoc.** `:60-62` sets `C = Σ w_k C_k` with weights frozen by "domain authorities … pre-outcome." No mechanism prevents authorities from being selected after pilot data. Given that BS1 and BS4 both depend on `C`, this is the protocol's largest analytic loophole.

**E.3.4 — Blinding is likely infeasible and the protocol does not say so.** §5 requires blinded adjudicators with "treatment markers stripped." Agent-authored and human-authored diffs differ in size, commit cadence, comment style, and test structure. `beyond-the-specification.md:211` even makes blinded distinguishability a *decision criterion* for `LG` vs `IS` — so the protocol simultaneously assumes assessors cannot tell arms apart (for outcome blinding) and tests whether they can (for distinctiveness). Both cannot hold.

**E.3.5 — Statistical structure is sound.** Intersection–union safety gating before benefit testing, Holm across the AF/BS family, FDR for secondary, one-sided 0.025 for NI, crashes counted as failure not missingness, `r_upper = -ln(α)/E` for zero-event bounds. This is competent design. My criticism is that it is competent design with every number removed — an architecture, not a preregistration, exactly as `:166` admits.

---

## F. Governance, accountability, and security audit

### F.1 Coverage against the brief's required domains

| Required domain | Coverage | Location / gap |
|---|---|---|
| Authority | **STRONG** | Seven-way decomposition, `agent-first-human-second.md:82-90`. Best conceptual contribution in the repository. |
| Responsibility allocation | **MODERATE** | `:140` allocates across vendors/deployers/executives/operators — but unattributed to Nissenbaum/Elish, and with no mechanism. |
| Liability | **ABSENT** | No engagement with product liability, the revised EU PLD, or contractual allocation. `:156` disclaims legal compliance, which is a scope statement, not an analysis. |
| Affected publics | **ABSENT** | 0 occurrences. Users of agent-built software are never treated as stakeholders with claims. |
| Labour | **NEAR-ABSENT** | One list item at `:21`. A thesis literally named "human-second" that does not analyse labour effects is conspicuous. |
| Deskilling | **ABSENT** | 0 occurrences. Bainbridge is a candidate at `adversarial-review-notes.md:47`, unmapped. This is the most predictable objection to the thesis and it is unanswered. |
| Environmental cost | **ABSENT** | 0 occurrences. The protocol's `TC` (§6) includes `C_compute` as *money*, never as energy. |
| Moral crumple zones | **PARTIAL** | Named at `adversarial-review-notes.md:18` and echoed at `agent-first-human-second.md:140`, but the concept is used without its source and the papers do not test whether their own design creates one. **`README.md`'s "humans … ownership of residual risk" plus a named single "risk acceptor" (`:90`) is a textbook crumple-zone architecture.** The repository identifies the risk in review notes and then instantiates it in the design. |
| Meaningful control | **MODERATE, MIS-SOURCED** | Defined at `agent-first-human-second.md:50` and operationalised as a protected outcome (`preregistration-evaluation-protocol.md:82`). Strong operationalisation; no engagement with the term's literature. |
| Contestability | **ABSENT** | 0 occurrences. No mechanism by which an affected party challenges an agent-made decision. |
| Auditability | **STRONG** | SSDF/SLSA/OpenInference (`agent-first-human-second.md:110-116`), with correct limits stated at `:112`. |
| Privacy | **WEAK** | One sentence at `:116` ("Sensitive traces also create privacy and security risks"). The architecture *requires* pervasive tracing; the privacy consequence gets nine words. |
| Security | **MODERATE** | Indirect prompt injection is well-handled (`:74-76`, AF-S10). But no treatment of supply-chain compromise of agent tooling, model-weight integrity, or agent-to-agent trust. |
| Incident response | **WEAK** | Listed as an activity (`:23`, `:36`) and as protocol T3 work, never analysed. |
| Correlated assurance failure | **STRONG** | `:52`, `:130`, `:146`; `adversarial-review-notes.md:24`; `CMER` metric in protocol §6. Genuinely well done. |

### F.2 The three governance findings I would press hardest

**F.2.1 — The design instantiates the crumple zone it warns about.** `README.md` §Purpose assigns humans "ownership of residual risk"; `agent-first-human-second.md:90` names a single "accountable institution/person" for risk acceptance. Combined with (a) automation complacency that training cannot prevent (#20), and (b) METR's demonstration that practitioners misjudge their own AI-assisted effectiveness by ~39 percentage points (#4), the named risk acceptor is a person who *cannot* reliably know what they are accepting. `:140` asserts responsibility "must not collapse onto a nominal approver" — but the architecture provides no mechanism preventing it, and `adversarial-review-notes.md:18` already identified this. Between review note and paper, the warning survived and the fix did not.

**F.2.2 — Runtime assurance is an assurance case with no confirmation-bias defence.** The layered model (`beyond-the-specification.md:148-157`) is structurally a safety case: claims, sub-claims, evidence, gates. Leveson's standing objection (#24) — that such structures select supporting evidence and manufacture unwarranted confidence — applies with *greater* force when agents both produce the artifact and generate the evidence. `README.md` §Caveats lists "deceptive or incomplete assurance artifacts" as a risk; neither paper addresses it architecturally. The protocol's `CMER` metric measures common-mode *misses*, not systematically *biased assurance construction*. Different failure mode; no control.

**F.2.3 — Legal timing.** EU AI Act high-risk obligations become enforceable 2026-08-02 (#25) — three days after the papers' stated draft date. `evidence-admissibility-ledger.md` §II.C correctly bounds what may be said about Arts. 12/14. Neither paper says anything. For a repository whose thesis is that agents should hold execution authority in enterprise settings, silence on the oversight regime taking effect that week is a substantive omission, not merely a scope choice.

---

## G. Repaired wording blocks

Each block is drop-in replacement text. Nothing here requires new empirical work — only accurate labelling and accurate attribution.

### G1 — README master thesis (`README.md:28`) — **BLOCKER**

**Current:**
> The next-generation SDLC will be agent-first and human-second in execution order, but not in moral or institutional authority.

**Repaired:**
> `FRONTIER PROPOSITION` This repository investigates whether a next-generation SDLC should be agent-first and human-second in execution order while remaining human-first in normative and institutional authority. It does not forecast that this arrangement will occur, and it does not claim that present evidence favours it. The proposition is stated so that it can be narrowed or rejected per task class: it fails wherever matched agent-led delivery is worse on quality, security, maintainability, recovery, total cost, or effective human control, and it is not yet supported anywhere, because the comparative studies described in the linked protocol have not been run.

### G2 — Paper I METR passage (`agent-first-human-second.md:60`) — **BLOCKER: misattributed citation**

**Current (second sentence):**
> In its dated Time Horizon 1.1 update, METR describes a suite emphasizing clean, self-contained, automatically scored work and warns that measurements above 16 hours are unreliable with that suite ([METR, 2026-01-29](https://metr.org/blog/2026-1-29-time-horizon-1-1/)).

**Problem:** verified absent from the cited artifact (two independent fetches). The sentence "Measurements above 16 hrs are unreliable with our current task suite" is on the live `metr.org/time-horizons/` dashboard (last updated 2026-05-08), which `source-pinpoint-register.md:74` itself excludes from release-stable evidence. The "clean, self-contained" characterisation traces to the arXiv appendix (BS-S7), not to the blog.

**Repaired:**
> `EVIDENCE` METR's time horizon is the human-expert task duration at which an evaluated model-and-scaffold is predicted to succeed at a stated probability; METR states directly that "[t]ime horizon is not the length of time AIs can work independently," describing it instead as the amount of serial human labour replaceable at a 50% success rate ([Kwa, METR note, 2026-01-22](https://metr.org/notes/2026-01-22-time-horizon-limitations/)). All tasks in the evaluated suite are automatically scorable, which METR notes reduces open-endedness and the need for value judgements ([Kwa et al., arXiv v4](https://arxiv.org/abs/2503.14499v4), PDF p. 19). In the Time Horizon 1.1 release (2026-01-29), human baseline times were measured for only 5 of 31 tasks estimated at 8 hours or longer; the remainder use estimated durations.
>
> `INFORMED HYPOTHESIS` METR's live results dashboard additionally states that measurements above 16 hours are unreliable with the current task suite. Because that page is continuously updated (last updated 2026-05-08 at the time of writing) and is not a versioned artifact, this repository records it as a dated observation of a dynamic source rather than as release-stable evidence, consistent with the [pinpoint register](../research/source-pinpoint-register.md).

**Also repair the register** (`source-pinpoint-register.md:74`) to record that the 16-hour statement is located on `metr.org/time-horizons/`, not on the TH1.1 blog, and to add the 2026-01-22 note as a dated, citable source for the not-autonomy-duration claim.

### G3 — Paper I abstract (`agent-first-human-second.md:15`)

**Current:**
> Current evidence instead shows that measured coding performance depends on task construction, interfaces, scaffolds, environments, and evaluation horizons, while bounded human studies and security research identify comprehension, confidence, and tool-use risks.

**Repaired (adds the omitted disconfirming evidence):**
> Current evidence instead shows that measured coding performance depends on task construction, interfaces, scaffolds, environments, and evaluation horizons, and that headline benchmark figures are sensitive to solution leakage and test strength. Human-subject evidence is mixed and, on the population closest to this paper's subject, adverse: one randomized trial found a bounded greenfield task completed 55.8% faster with assistance, while a randomized trial of experienced maintainers working on mature repositories found completion times 19% *longer* with AI tools, in a sample where participants estimated a 20% speedup. Bounded studies and security research further identify comprehension, confidence, and tool-use risks. Agent-first delivery is therefore treated as a frontier proposition, and the divergence between measured and perceived effectiveness is treated as a first-order threat to meaningful human control rather than as noise.

### G4 — Independent assurance definition (`agent-first-human-second.md:52`) — circularity

**Current:**
> **Independent assurance.** Evaluation separated enough in incentives, context, permissions, implementation, and error sources to reduce common-mode failure.

**Repaired:**
> **Independent assurance.** Evaluation whose separation from the executor is *declared in advance* along seven registered dimensions — model lineage, prompt and context, retrieval and memory, implementing team, tools and permissions, test provenance, and reporting incentives — and whose adequacy is *measured after the fact* as common-mode escape rate (`CMER`). Independence is a property of the declared separation vector, not of the outcome it is intended to produce; describing an evaluator as independent because failures did not correlate is circular. A second invocation of the same model with the same context has a null separation vector and is not independent regardless of observed agreement.

### G5 — Paper II abstract, corpus sentence (`beyond-the-specification.md:19`) — **BLOCKER: negative existential from n=5**

**Current:**
> A five-source primary/first-party doctrine corpus now establishes a narrower real position… The corpus does not establish a representative modern school demanding a frozen complete specification before every investigative execution; its strongest modern sources explicitly preserve iteration and feedback.

**Repaired:**
> A purposive five-source corpus of first-party and primary artifacts documents a narrower attributable position: specifications may be authoritative artifacts from which implementation is generated, approved, regenerated, or judged. The corpus is not a systematic search and therefore cannot establish what any school of practice does or does not demand; it can only show what these five artifacts say. Within it, no artifact requires a frozen complete specification before all investigative execution, and the strongest modern entries explicitly preserve iteration and feedback — though one core entry does require confirming that requirements are complete before approval. The corpus is also composed entirely of vendor documentation, practitioner writing, an unreviewed preprint, and a 2014 standards guide; it contains no peer-reviewed proponent. Whether a scholarly proponent of specification-as-primary-controller for agent teams exists is an open question this paper has not resolved, and one that would materially narrow the paper's target if answered negatively.

### G6 — Proponent attribution (`beyond-the-specification.md:33`) — **corpus's own exclusion rule violated**

**Current:**
> GitHub Spec Kit and Piskala explicitly frame specifications as primary/source artifacts and code as generated or subordinate output.

**Problem:** verified — Piskala's abstract presents a three-level taxonomy plus "a decision framework helping practitioners determine when SDD provides value and when simpler approaches suffice." Under `complete-spec-doctrine-corpus.md:48`, describing an endpoint without endorsing it makes a source a taxonomist, not a proponent.

**Repaired:**
> GitHub Spec Kit frames specifications as the primary artifact and code as generated output, while also permitting exploratory generation from specifications that "do not have to be 'complete.'" Piskala names spec-as-source as the most radical of three levels but *taxonomises rather than advocates*, supplying a decision framework for when specification-driven development adds value and when simpler approaches suffice; under this corpus's own exclusion rule, Piskala is a source for the taxonomy, not a proponent of the doctrine. Tessl, a commercial vendor, requires stakeholder-approved specification before nontrivial implementation and asks approvers to confirm requirements are complete, while exempting trivial changes and permitting retroactive specification for emergency hotfixes. Allegro's engineering blog advocates a living specification as single source of truth while explicitly denying that a perfect specification exists and stating that spec-as-source is not yet its practice. OMG's MDA guide supplies a bounded historical model-to-executable lineage. These positions are not interchangeable, none is peer-reviewed, and none licenses the claim that all decision-relevant knowledge must be frozen before exploration.

### G7 — Completeness definition (`beyond-the-specification.md:64`) — **the Zave–Jackson repair**

**Current:**
> **Completeness.** Not document length. Candidate dimensions include behavioral, interface, exception, decision, and traceability coverage. The paper cannot test its thesis until completeness has an operational measure.

**Repaired:**
> **Completeness.** Not document length, and not a property of a document in isolation. Following the standard requirements-engineering formulation, a specification `S` is adequate for requirements `R` given domain knowledge `W` when `S ∧ W ⊨ R` [Zave and Jackson 1997]. On this account "incomplete specification" is ambiguous between three distinct failures: `R` is unknown or contested; `W` is unknown, wrong, or changing; or `S` fails to entail `R` even given a correct `W`. This paper's thesis concerns primarily the second and third — that `W` is frequently discoverable only through execution, so that an `S` fixed before execution is evaluated against a `W` its authors did not have. The five measured dimensions in the linked protocol (behavioural, interface, exception, decision, traceability) are proxies for entailment coverage, not definitions of it, and the paper reports them separately because an aggregate can conceal a critical omission.

*Rationale: this converts Paper II's admitted un-testability into a testable claim, and it changes the argument's target from "documents are too short" to "documents are evaluated against the wrong domain model" — which is both stronger and better supported by BS-S8 and BS-S9.*

### G8 — Epistemic label split (`beyond-the-specification.md:112`; same pattern at `agent-first-human-second.md:112`)

**Current:**
> `EVIDENCE` These systems demonstrate different mechanisms of within-evaluation action revision or across-attempt textual memory on bounded tasks. They do not establish durable learning, organization-level knowledge revision, or independent assurance.

**Problem:** the first sentence is observation; the second is a negative scope judgement no source can supply. `README.md` §Rules for mixed claims requires splitting.

**Repaired:**
> `EVIDENCE` SWE-agent revises actions within an evaluation episode through environment feedback; Reflexion retains textual reflections in an episodic buffer across a small number of trials; AgentCoder iterates against generated tests on code-snippet benchmarks.
>
> `INFORMED HYPOTHESIS` Because none of these evaluations was designed to measure persistence beyond an episode or trial sequence, they provide no basis for claims about durable organisational learning or independent assurance. This is a statement about the limits of the available study designs, not a demonstrated absence of the capability.

### G9 — Paper II steelman (`beyond-the-specification.md:70-72`) — **BLOCKER: category error**

**Current opening of §4:**
> The strongest defender does not insist on a frozen prose document. The defender argues that explicit artifacts externalize intent, constrain unreliable generation, stabilize interfaces, preserve institutional memory, enable audit and testing, make disagreement visible, and support formal reasoning.

**Repaired (adds the missing on-target steelman):**
> Two distinct defences must be separated, because this paper attacks only one of them.
>
> The first is the case for explicit artifacts in general — that they externalise intent, constrain unreliable generation, stabilise interfaces, preserve institutional memory, enable audit and testing, make disagreement visible, and support formal reasoning. This paper does not contest that case, and the sources below establish it.
>
> The second is the case for specification as *primary controller* — the position this paper does contest. Its strongest form is not a vendor workflow but model-driven engineering, which has a fifteen-year empirical record including industrial surveys, interview studies, and controlled maintainability comparisons, and correct-by-construction practice, whose deployment record includes a driverless metro signalling system developed from roughly 110,000 lines of formal model with no functional defects reported after proof completion. That record is the real challenge to this paper's bottleneck hypothesis: it is the case where the specification-to-code ratio is most extreme and the outcome is nonetheless excellent. This paper's position is that such results depend on stable, formalisable hazards and severe consequences — the conditions in its retention rule — and it concedes that it has not analysed a high-assurance case in sufficient depth to make that boundary claim empirically rather than analytically.

### G10 — Protocol fidelity thresholds (`preregistration-evaluation-protocol.md:49`)

**Current:**
> **Agent-first** requires agents to (a) perform >50% of preregistered technical action units, (b) originate >50% of implementation choices, and (c) consume >50% of execution effort excluding independent assurance/mandatory gates.

**Repaired:**
> **Agent-first** is reported as a three-component fidelity vector rather than a single threshold: (a) share of preregistered technical action units performed by agents, (b) share of implementation choices originated by agents, and (c) share of execution effort attributable to agents, excluding independent assurance and mandatory gates. Components (a) and (b) require a majority share for an arm to be described as agent-first; the study must register that cutoff, its authority, and its rationale in the Threshold Registry alongside every other numerical margin, and must report a sensitivity analysis at adjacent cutoffs. Component (c) is reported but is **not** a fidelity criterion, because agent effort share falls as agent efficiency rises: an efficient agent-first system would otherwise fail its own treatment definition. All three components are reported separately in every result.

### G11 — README L5/partial-L6 (`README.md:64`) — **BLOCKER: unmet definitional obligation**

Either the papers must define the terms, or the README must stop promising they will. Minimum honest repair to `README.md:64`:

> The repository uses **L5** and **partial-L6** as provisional shorthand for high-autonomy teaming arrangements. These labels do not imply an accepted industry standard. **As of this draft, neither current paper defines or uses these terms; Paper I instead decomposes autonomy into seven named authorities (proposal, decision, execution, assurance, release, recovery, risk acceptance) and confines its claims to bounded technical execution. Readers should treat L5/partial-L6 as an open research construct of this repository, not as a described property of either paper's model. Any future paper using the terms must define the autonomy, authority, supervision, persistence, and escalation properties it assigns to them, and must state their relationship to the seven-authority decomposition.**

---

## H. Internal contradiction and source-attribution audit

### H.1 Contradictions — verified

| ID | Contradiction | Location A | Location B | Severity |
|---|---|---|---|---|
| H1 | 16-hour claim excluded from release-stable evidence — and used as `EVIDENCE` | `source-pinpoint-register.md:74`; `validation-report.md` "Remaining source blockers" ¶2; `adversarial-review-notes.md` "METR claims … the exact live-page 16-hour threshold is excluded rather than laundered" | `agent-first-human-second.md:60` | **BLOCKER** |
| H2 | 16-hour claim attributed to TH1.1 blog; verified to live on `metr.org/time-horizons/` | `agent-first-human-second.md:60` | Direct fetch ×2 (blog: absent) + ×1 (dashboard: verbatim present) | **BLOCKER** |
| H3 | README requires papers define L5/partial-L6; neither does | `README.md:64`, `:94`, `:104` | `papers/` — 0 occurrences (grep) | **BLOCKER** |
| H4 | README forecast recast in papers but not in README | `adversarial-review-notes.md:7`; `preliminary-evidence-audit.md` §Artifact dispositions | `README.md:28` (unchanged); `agent-first-human-second.md:19` (repaired) | **BLOCKER** |
| H5 | Corpus exclusion rule vs. paper's use of Piskala | `complete-spec-doctrine-corpus.md:48` | `beyond-the-specification.md:33` | HIGH |
| H6 | Protocol forbids invented thresholds; invents three | `preregistration-evaluation-protocol.md:166`, `:92-100` | `preregistration-evaluation-protocol.md:49` | MED-HIGH |
| H7 | Blinding assumed (outcome adjudication) and tested (distinctiveness) simultaneously | `preregistration-evaluation-protocol.md` §5 | `beyond-the-specification.md:211` | MEDIUM |
| H8 | Conformance-is-not-adequacy argument vs. oracle-conformance as primary outcome | `beyond-the-specification.md:118-120` | `preregistration-evaluation-protocol.md` §6 ("hidden independent oracle") | MEDIUM |
| H9 | Immutable-version rule applied in Paper I, not Paper II | `source-pinpoint-register.md:52`, `:60` (v3 pinned); `agent-first-human-second.md:23` (v3) | `beyond-the-specification.md:110` (`abs/2405.15793`, `abs/2312.13010` — unversioned, resolve to latest) | MEDIUM |
| H10 | Corpus records a completeness-confirmation requirement, then synthesises "no complete specification demanded" without adjudicating the tension | `complete-spec-doctrine-corpus.md:23` (Tessl "requirements are complete"; **verified** in original) | `complete-spec-doctrine-corpus.md:36`; `beyond-the-specification.md:19` | MEDIUM |
| H11 | Spec Kit contains both a completeness requirement and a completeness exemption; corpus reports both but the paper cites only the exemption direction | `complete-spec-doctrine-corpus.md:22` (both recorded — **verified**) | `beyond-the-specification.md:33`, `:39` | MEDIUM |

### H.2 Arithmetic and consistency checks that **pass**

Reported for fairness — I checked these expecting errors and found none:

- **"28 of 29 pinpoints"** (`source-pinpoint-register.md:128`): AF-S1…AF-S14 = 14 entries, AF-S11 blocked → 13 verified, matching `claim-source-map-agent-first.md:5` ("Thirteen of fourteen"). BS-S1…BS-S15 = 15, all verified, matching `claim-source-map-beyond-specification.md:5` ("All fifteen"). 14+15 = 29 distinct; 13+15 = 28 verified. **Consistent.**
- **"exactly 1 explicit BLOCKED source row"** (`validation-report.md`): AF-S11 only. **Consistent** across register, both maps, and both papers.
- **AF-S11 exclusion is genuinely enforced:** `agent-first-human-second.md:132` explicitly declines the Simplex analogy. This is the repository's best single instance of discipline and I want it recorded as such.
- **`research/openalex-evidence.json`** is accurately described at `README.md:365` — seven HTTP 429 errors, zero works, correctly labelled non-evidence.
- **All nine research files** referenced at `README.md:355-363` exist in the snapshot.

### H.3 Source-attribution audit — unattributed prior art

The following passages assert or restate positions with established scholarly owners, without attribution. None is plagiarism; all are attribution gaps that a reviewer at a software-engineering venue would flag.

| Passage | Restates | Owner |
|---|---|---|
| `agent-first-human-second.md:140` "Responsibility must not collapse onto a nominal approver" | Moral crumple zone; problem of many hands | Elish 2019; Nissenbaum 1996 |
| `agent-first-human-second.md:50` "Meaningful human authority" | Meaningful human control (tracking/tracing) | Santoni de Sio & van den Hoven 2018 |
| `agent-first-human-second.md:164` AF3 situation-awareness degradation | Ironies of automation; automation complacency | Bainbridge 1983; Parasuraman & Manzey 2010 |
| `beyond-the-specification.md:102` "complete in sections and still fail semantically" | Theory is not reconstructible from documentation | Naur 1985 |
| `beyond-the-specification.md:64` completeness dimensions | `S ∧ W ⊨ R` entailment adequacy | Zave & Jackson 1997 |
| `beyond-the-specification.md:120` conformance vs adequacy | Bounds of formal methods | Hall 1990 |
| `beyond-the-specification.md:37`, `:154` "independent gates" / runtime assurance | Assurance case; and its confirmation-bias critique | Kelly (GSN); Leveson |

---

## I. Strongest opposing position (steelman)

Stated as strongly as I can make it, against both papers, without caricature.

---

**"The specification is not the bottleneck. Shared understanding is — and the layered alternative makes it worse while claiming to make it better."**

Start from the strongest ground the repository itself concedes. Paper II admits at `:194` that living artifacts are "substantially" specifications under another name. Paper I admits at `:106` that the living blueprint differs from a design document only in degree of reconciliation. Both admissions are correct, and they are fatal to the novelty claim — but the deeper point is that they are fatal in a specific direction the papers do not consider.

**First: the papers have the causal story backwards.** Naur established forty years ago that a program's theory lives in the people who built it and cannot be reconstructed from artifacts. The specification was never the *repository* of understanding; it was a *forcing function* for producing it. Writing the specification is what makes a team confront the ambiguity. Remove the forcing function and you do not liberate discovery — you remove the occasion on which humans were compelled to form the theory. In a world where agents write the artifacts, the human theory is not merely undocumented; it is never formed at all. Paper II treats specification cost as overhead. It is the price of the only mechanism we know for manufacturing shared understanding under time pressure, and no substitute is proposed — "uncertainty registers" (`:156`) are artifacts, and artifacts are exactly what Naur showed do not carry theory.

**Second: the empirical evidence closest to the papers' claim points the wrong way.** The randomized trial run on the population that most resembles the papers' subject — experienced developers, real tasks, mature repositories — found a 19% *slowdown*, in a sample that believed it had gained 20%. That single result damages three separate load-bearing claims simultaneously. It undermines the throughput premise. It undermines AF3's assumption that comprehension degradation is measurable by asking people. And it undermines the entire architecture of "meaningful human authority," because a risk acceptor who is wrong about their own productivity by 39 percentage points is not positioned to accept residual risk on anyone's behalf. Add Parasuraman & Manzey's finding that automation complacency is not preventable by training or instruction, and the human-authority layer becomes ceremonial by construction — precisely the failure `adversarial-review-notes.md:16` names and neither paper prevents.

**Third: the critique has no opponent, and its own corpus proves it.** The corpus contains vendor documentation, a company blog, a taxonomy preprint that explicitly says when *not* to use the method, and a 2014 standards guide. Every modern entry preserves iteration. The corpus does not merely fail to establish the strong doctrine — it establishes that the practitioners nearest the doctrine already hold the position Paper II is proposing. GitHub permits exploratory generation from incomplete specifications. Allegro denies that perfect specifications exist and requires implementation feedback. Tessl permits retroactive specification for hotfixes. Paper II's "layered living governance" and Allegro's "spec-anchored co-evolution" are, on the evidence assembled, the same practice under different names — which is exactly what `:194` concedes and `:211` defers to a study nobody has run.

**Fourth: where specification-as-controller is genuinely tested, it wins.** Paris Métro Line 14: roughly 110,000 lines of B model, ~86,000 lines of generated Ada, no functional defects reported after proof completion, in continuous operation since 1998. That is the bottleneck hypothesis's maximal adverse case — an extreme specification burden — producing an outcome no adaptive method has matched. Paper II's retention rule concedes this domain in the abstract and never analyses it, which means BS6 cannot fire and the boundary is asserted rather than located.

**Fifth: the alternative concentrates authority while claiming to distribute it.** The layered model is an assurance case. Assurance cases select confirming evidence — a critique that is decades old and unanswered here. When the agents that produce the change also produce the traces, the tests, the provenance, and the reconciliation, "independent gates" describes a topology, not an independence property. Paper I's own `CMER` metric measures whether evaluators miss what executors missed; it does not measure whether the assurance artifact was *constructed to persuade*. Nothing in either paper distinguishes an agent team that is safe from an agent team that is good at producing evidence of safety — and the second is precisely what optimisation pressure produces.

**Concession, so this is a steelman and not a mirror-image dogma.** The papers are right that prior completeness is the wrong *objective*; right that conformance is not adequacy; right that authority is multidimensional; right that peer-agent review is not independence; right that provenance is not correctness. The seven-authority decomposition is a real contribution and I would adopt it. The correct conclusion is narrower than either paper's: **specifications should be minimal, formal, and machine-checkable rather than comprehensive and prosaic — and the human effort saved must be reinvested in maintaining human theory, not harvested as throughput.** That is a position both papers are close to and neither states, because both are organised around whether agents should lead rather than around what humans must retain in order for anyone's authority to be meaningful.

---

## J. Residual uncertainty and prioritized research plan

### J.1 What I could not determine

| Uncertainty | Why it remains | Effect on this review |
|---|---|---|
| **OMG MDA Guide (DC-S5) pinpoints** | PDF text extraction returned corrupted binary; no page or quotation confirmed | DC-S5's four pinpoints are **unverified by me**. I do not allege error. My corpus-composition finding (B3) holds regardless, since MDA is a 2014 standards guide either way. |
| Whether the TH1.1 blog *ever* contained the 16-hour sentence | Blog is dated but I cannot inspect its history | If it did and was edited, the citation is stale rather than misattributed. **Either way the claim is not verifiable at the cited URL today**, which is disqualifying for release. Register repair (G2) is required in both cases. |
| Whether a peer-reviewed proponent of specification-as-primary-controller for agent teams exists | I ran targeted, not systematic, search | I state this as an open question (BS7), not as an established absence. Making that claim would repeat the exact error I charge at B9. |
| Exact figures in Aleithan et al. | DISCOVERY-level only | I report the direction (12.47% → ~3.97%) as attributed to that preprint, not as verified fact. |
| Whether the papers' authors deliberately narrowed scope from L5/L6 | Not inferable from artifacts | I report the gap, not a motive. |

### J.2 Prioritized plan

**Tier 0 — before any further drafting (days)**

1. **Repair `agent-first-human-second.md:60`** using G2, and repair `source-pinpoint-register.md:74` to record the correct location of the 16-hour statement. Add METR's 2026-01-22 note as a dated source. *This is the one finding that would, alone, sink the papers at review: a claim labelled `EVIDENCE` that is not at its citation.*
2. **Repair `README.md:28`** using G1. The public thesis has been under a standing repair order from two internal controls and is still unrepaired.
3. **Resolve L5/partial-L6** — either define them in Paper I or apply G11. State plainly which thesis the papers actually defend.
4. **Add the METR RCT** to Paper I §4.2, `claim-source-map-agent-first.md`, and the pinpoint register. Apply G3.
5. **Re-run the link/pinpoint validator with content assertions, not status codes.** `validation-report.md` reports 66 URLs checked and 50×HTTP 200 — and HTTP 200 is exactly what the miscited METR blog returns. A checker that verifies reachability while the register verifies content is a gate with a hole in the middle: B1 passed both. Add a step that greps each cited artifact for its claimed pinpoint string.

**Tier 1 — before claiming the papers are review-ready (weeks)**

6. **Read and map the constitutive set:** Zave & Jackson, Naur, Hall. Apply G7. This converts Paper II's admitted un-testability into a testable thesis and is the highest-value single change available.
7. **Systematically search for a scholarly proponent** (ICSE, FSE, RE, TOSEM, TSE, MODELS; 2023–2026). Register BS7. If none exists, retitle Paper II from "An Academic Critique of Specification-Driven Development" to something like "Prior Completeness as a Control Objective for Agent-Led Delivery" and drop the critique framing.
8. **Add the on-target steelman** (G9): MDE empirical corpus and the B-method record. Without it, `README.md` principle 6 is not satisfied.
9. **Apply G4, G5, G6, G8, G10.** Fix H9 by pinning arXiv versions in Paper II.
10. **Add the missing benchmark caveat** (B10) at all three occurrences of the 12.47% figure, and add solution leakage and repository-selection to `adversarial-review-notes.md`'s prohibition list.

**Tier 2 — governance completion (weeks)**

11. Write the absent governance material: deskilling (Bainbridge, Parasuraman & Manzey), affected publics and contestability, environmental cost with `C_compute` reported in energy as well as money, and a crumple-zone self-assessment of the repository's own named-risk-acceptor design.
12. Engage EU AI Act Arts. 12/14 within the bounds `evidence-admissibility-ledger.md` §II.C already sets.
13. Add an assurance-case confirmation-bias control to the layered model, distinct from `CMER`.

**Tier 3 — empirical (months, and only after Tier 0–2)**

14. Freeze the Threshold Registry for **one** stratum. T1 or T2, one claim — BS2 (discovery classification) or AF5 (equal-compute nested assurance) are the two ready falsifiers.
15. Pilot the awareness instrument. AF3 cannot run without it, and the METR RCT's perception gap indicates self-report will not serve.
16. Resolve H7 by deciding whether blinding is achievable; if not, redesign the distinctiveness test as the primary use of assessor judgement.

### J.3 Closing assessment

The repository's controls are better than its papers, and its papers are better than its README. That ordering is the diagnosis. The internal review machinery correctly identified the 16-hour problem, the forecast-as-finding problem, and the straw-opponent problem — and in each case the finding was recorded while the artifact went unrepaired, or was repaired in one file and not the others. `validation-report.md` reports `PASS` on the preregistration gate and `QUALIFY` on the source gate while `agent-first-human-second.md:60` carries a citation to a page that does not contain its claim.

The fix is not more controls. It is enforcing the ones that exist against the current text, in every file, and being willing to let the README lose the thesis the papers have already given up.

---

**Compliance note.** No repository file was created, modified, deleted, staged, committed, or pushed. All inspection was read-only. Nine original artifacts were fetched directly at pinned commits or dated URLs; one (OMG MDA) was attempted and is reported as inaccessible rather than counted as verified; fifteen further sources are labelled DISCOVERY ONLY and are not used as claim support.
