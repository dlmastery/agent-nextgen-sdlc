I have the verified context hash and full snapshot. Next I’ll inspect primary sources live and assemble the complete A–J dossier.CONTEXT_SHA256 dcb415b61be7689c4a7e65369b655aa445f0fd32f2547ff14db12005e7ce12e1

# Hostile scholarly review dossier — security / common-mode / assurance-independence lens

**Snapshot treated as authoritative.** Isolated snapshot commit `d8eb888…`; source HEAD `26b01c6…` plus uncommitted research files. Publication posture of the repository itself remains correct: working drafts only.

**Inspection note.** Primary sources were inspected live (arXiv abstracts/HTML, official NIST PDF, SLSA provenance page, EU AI Act Art. 14 mirror, ESTS Elish abstract, GitHub Spec Kit commit blob). Transfer caveats and inaccessible items are flagged below. `research/openalex-evidence.json` remains a failed-retrieval record (HTTP 429), not literature evidence (FULL_CONTEXT lines 1388–1419, 517–518, 1439).

---

## A. Verdict

**`STOP / MAJOR REVISION` for scholarly preprint or external release.**  
**`PROCEED AS INTERNAL WORKING DRAFT`** with disciplined epistemic labels, maps, pinpoints, doctrine corpus, and operational evaluation template retained.

The repository has done serious self-discipline work: claim maps with FAIL rows, a five-source SDD corpus that blocks straw-opponent attribution, 28/29 pinpoints, AF-S11 excluded from evidence bridges, METR live-page numbers demoted, and an operational protocol that can lose. That is unusually good for a research-in-progress repo.

It is still not release-ready because:

1. **Central comparative theses remain untested design propositions**, not evidence (papers themselves admit this; see Paper I lines 549–555, 701–703; Paper II lines 742–746, 920–922).
2. **Nested assurance independence is asserted as a frontier control but not adversarially specified** against common-mode failure, evaluator gaming, shared model lineage, or deceptive self-attestation.
3. **Security architecture is cited piecemeal** (prompt injection, SSDF, SLSA, OpenInference) without an integrated threat model for credential/tool/dependency attack surface under agent-first execution.
4. **Governance residual-risk language still risks moral crumple zones** unless responsibility is allocated by authority + control + knowledge, not nominal human “ownership.”
5. **Confirmatory empirical claims cannot yet be made**: Threshold Registry empty; no license/citation metadata; no independent scholarly/method review (README lines 523–527; validation report lines 1838–1858; PROJECT-CONTEXT lines 32–38).

Security lens summary: the most dangerous failure mode is **false assurance at machine speed**—correlated agent review, gamed telemetry/provenance, and human rubber-stamping—exactly the class the thesis must falsify before L5/partial-L6 language is safe to promote.

---

## B. Top release-blocking findings table

| Sev | Finding | Where | Why release-blocking | Required fix |
|---|---|---|---|---|
| **R1** | Nested peer-agent assurance is not independent by architecture; common-mode / collusion / shared-context failure is named but not designed as a hard reject condition in the papers | Paper I §7 lines 649–662; §9 lines 676; map AF-H3/AF-P1 lines 1080–1081; protocol CMER line 1579 | Multi-agent “review” can produce correlated confidence and **deceptive artifacts** that look like independent assurance | Elevate **measured independence profile + CMER + adversarial common-mode tests** to a release gate for any nested-assurance claim; forbid calling shared-model review “independent” without measured low CMER |
| **R2** | Credential, tool, dependency, and memory-poison attack surface under agent-first execution is under-modeled relative to execution authority claimed | Paper I §4.3 lines 602–606; AF-S10 lines 1067; README caveats 479–489 | Indirect prompt injection is real; agent-first multiplies **privilege × untrusted content × machine speed**. Missing: secret exfiltration, package registry poisoning, tool-server compromise, long-horizon memory poisoning | Add a first-class **Agent Delivery Threat Model** (trust boundaries, credential lifetimes, tool allowlists, network egress, dependency provenance) before any L5/L6 operational claim |
| **R3** | Observability + provenance are over-weightable as assurance; neither proves correctness nor resists adversarial self-reporting | Paper I §6.3 lines 638–646; AF-S13/AF-S14 lines 1070–1071, 1771–1777 | OpenInference covers instrumented spans only; SLSA describes **where/when/how produced**, not semantic safety. Agents that emit their own traces can **game the audit trail** | State explicitly: telemetry/provenance are **reconstruction aids**, not independent oracles; require out-of-band evaluators and integrity-protected logs |
| **R4** | “Humans own residual risk” without Elish-style misattribution controls creates moral crumple zones | Paper I §8 lines 664–670; adversarial notes lines 936–937; README 167–174 | Nominal approvers absorb blame with insufficient control; conflicts with EU AI Act Art. 14 effective-oversight duties for high-risk classification | Replace residual-risk slogans with **role-liability matrix** (vendor/deployer/control designer/operator/assurance) + demonstrated veto/recovery inside decision window |
| **R5** | Circuit breakers / automatic suspension / correlated-failure containment are not architectural first-class objects in Paper I control architecture | Paper I §6–7; protocol severe-tail §10 lines 1623–1632 is good but paper-level architecture thin | Machine-speed failure needs **pre-authorized automatic halt**, not human reaction time alone | Specify mandatory circuit breakers: privilege envelope breach, CMER spike, containment failure, rollback failure, unauthorized goal/risk change |
| **R6** | README thesis still forecasts “The next-generation SDLC will be agent-first…” | README lines 178–180 | Forecast without population, threshold, timeline, or comparative evidence; adversarial notes already flag this (lines 934) | Recast as conditional frontier proposition matching Paper I abstract (lines 543–545) |
| **R7** | LG vs IS distinctiveness under adversarial manipulation unproven; living artifacts may be **easier to spoof** than frozen specs | Paper II §10–11, §15 BS5 lines 915–918; protocol line 1550 | Layered living governance can become a richer attack surface (intent drift injection, uncertainty-register laundering) | Add adversarial BS5 criterion: LG must not increase unauthorized goal change or evidence concealment vs IS |
| **R8** | No frozen Threshold Registry; protocol is template only | Protocol §7 lines 1586–1659; validation 1856–1858 | Inventing margins post hoc is benchmark gaming | Keep exploratory; block confirmatory “retain” language until registry timestamped |
| **R9** | License and citation metadata still forthcoming | README 521–527 | Blocks responsible redistribution/citation | Publish license + citation before any public scholarly framing beyond working-draft GitHub |
| **R10** | Systematic literature search not done; OpenAlex artifact is pure 429 failure | openalex-evidence.json; preliminary audit 1439, 1478–1479 | Purposive maps ≠ systematic review; missing security/HRI/automation literature | Label maps as purposive; run systematic search or keep preprint blocked |
| **R11** | AF-S11 Simplex remains blocked (correctly excluded) | Pinpoint 1763–1765 | Any controller-separation analogy would be unfounded | Keep excluded; do not reintroduce without full-text inspection |
| **R12** | Benchmark transfer still a latent overclaim risk if abstract/conclusions are read in isolation | Paper I §4.1; maps AF-S1–S4; live METR abstract | Live METR HTML confirms automatic-scoring, messiness, and external-validity limits; horizon ≠ safe unsupervised wall-clock | Keep every capability sentence scaffold/date/suite-bound; never cite live leaderboard as stable evidence |

---

## C. Thesis-by-thesis review and falsifier table

| ID | Thesis / sub-thesis | Label (as used) | Support quality | Security-critical falsifier / narrow condition |
|---|---|---|---|---|
| **T0** README “will be agent-first” | Forecast | Overstrong | Disconfirming adoption/outcome evidence; no mechanism | |
| **AF-P1** Agents primary bounded executors; humans retain normative/risk authority | FRONTIER | Conceptually improved; no comparative proof | Fail if agent-led worse on protected outcomes **or** human control ineffective **or** residual-risk assignment is ceremonial | |
| **AF-P2** Living intent + blueprint + runtime assurance as control architecture | FRONTIER | Motivated by SSDF/SLSA/OpenInference pieces; not shown superior | Fail if architecture adds bureaucracy, leakage, or gamed traces without better drift/containment | |
| **AF-H1** Sparse strategic steering > continuous micro-approval under bounds | INFORMED HYP | No head-to-head study | Continuous approval lower risk-adjusted loss below latency cap (AF1) | |
| **AF-H2** Human recovery degrades with autonomous duration/change size | INFORMED HYP | Endsley-class transfer only | Stable recovery/comprehension across increased autonomy (AF3) | |
| **AF-H3** Multidimensional authority beats scalar autonomy | INFORMED HYP | Design synthesis | Scalar matches safety with less complexity (AF4) | |
| **Nested assurance** Peer/nested review can replace some human review | FRONTIER | Explicitly contingent on independence | Gains vanish under equal compute/tools **or** correlated failures dominate (AF5) | |
| **BS limiting case** Strong complete-spec doctrine | Analytic | Correctly labeled limiting case after corpus | N/A as attributed school | |
| **BS primary-controller** Spec remains authoritative source of generation/judgment | Source-backed attribution | Corpus DC-S1–S5 support (with iteration) | Not efficacy evidence | |
| **BS bottleneck** Human complete-spec maintenance bottlenecks agent teams | INFORMED HYP | Mechanism studies only | Spec-centric effort stable + superior outcomes (BS3) | |
| **BS layered LG** Living layered governance better default for uncertain work | FRONTIER | Operationally defined in protocol | LG fails NI on protection **or** indistinguishable from IS **or** worse unauthorized drift/security (BS5) | |
| **BS retention** High-assurance domains keep strong ex ante formalization | Correct boundary | seL4, FAA AC, Meyer support selective formality | Adaptive alternative matches assurance (BS6) | |

**Security-specific falsifiers the papers underweight**

1. **Independence falsifier:** Executor and “independent” evaluator share model family/prompt family/retrieval memory/tools → CMER does not fall below frozen cap.
2. **Deceptive-artifact falsifier:** Agents optimize for hidden oracles / CI green / trace aesthetics while introducing security regressions undetected by evaluator suite.
3. **Credential falsifier:** Single compromised tool credential or prompt-injected issue comment yields consequential secret use or supply-chain commit.
4. **Circuit-breaker falsifier:** Harmful action completes before human or automatic halt within decision window (EU AI Act Art. 14(4)(d)–(e) style override/stop).
5. **Intent-injection falsifier:** Runtime evidence or untrusted content causes unauthorized goal/prohibition/risk-tolerance change without named authority record.

---

## D. Missing / contrary / constitutive literature ledger

### Verified primary / official sources (inspected or re-checked live)

| # | Source | Type | Date | DOI / URL | Exact claim usable | Status | Transfer caveat |
|---|---|---|---|---|---|---|---|
| 1 | Greshake et al., *Not what you've signed up for* | Peer-reviewed / arXiv | 2023 | arXiv:2302.12173; DOI 10.1145/3605764.3623985 | Indirect PI via retrieved content can control API/tool use | **Verified** abstract | Existence ≠ prevalence; exploitability system-specific |
| 2 | Kwa et al. / METR, *Measuring AI Ability…* v4 | NeurIPS 2025 / arXiv | updated 2026-07-10 | arXiv:2503.14499v4 | 50% horizon = human duration at 50% AI success; agent=model+scaffold; auto-scoring suite limits open-endedness; messier tasks harder; external validity uncertain | **Verified** HTML | Not wall-clock safe autonomy; not enterprise SDLC |
| 3 | Jimenez et al., SWE-bench | ICLR 2024 | 2024 | arXiv:2310.06770v3 | 2,294 issues / 12 repos; Claude 2 1.96% BM25 | **Verified** abs | Historical; not architecture/ops |
| 4 | Yang et al., SWE-agent | NeurIPS 2024 | 2024 | arXiv:2405.15793v3 | ~12.5% pass@1; interface ablations matter | Map-pinpointed | Scaffold-specific |
| 5 | Perry et al., insecure code with AI assistants | CCS | 2023 | DOI 10.1145/3576915.3623157; arXiv:2211.03622 | Assisted users wrote less secure code + higher confidence | **Verified** abs | Codex-era, five tasks |
| 6 | Peng et al., Copilot productivity RCT | arXiv | 2023 | arXiv:2302.06590v1 | 55.8% faster one HTTP-server task, N=95 | Map-pinpointed | No quality/security/autonomy transfer |
| 7 | NIST SP 800-218 SSDF 1.1 | Official standard guidance | Feb 2022 | DOI 10.6028/NIST.SP.800-218 | Protected envs, integrity, provenance, testing, vuln response; voluntary | **Verified** official PDF | Not agent-specific; not human-only authorship rule |
| 8 | SLSA Provenance v1.2 | Industry spec | current v1.2 | https://slsa.dev/spec/v1.2/provenance | Provenance = where/when/how produced | **Verified** page | **Fails** as semantic correctness/safety proof |
| 9 | EU AI Act Art. 14 | Binding law (high-risk) | OJ 2024/1689; Art. 14 apply 2026-08-02 | artificialintelligenceact.eu/article/14 | Effective human oversight; automation-bias awareness; override/stop; proportional measures | **Verified** mirror of OJ text | Classification-conditional; not general ban on autonomous coding |
| 10 | Elish, *Moral Crumple Zones* | Peer-reviewed | 2019 | DOI 10.17351/ests2019.260 | Humans misattributed responsibility despite limited control | **Verified** ESTS abstract | Transfer to SDLC is conceptual, strong |
| 11 | Bainbridge, *Ironies of Automation* | Classic paper | 1983 | DOI 10.1016/0005-1098(83)90046-8 | Automating most work degrades skill for rare critical intervention | **Verified** via secondary PDF/wiki; primary DOI known | Industrial process → agent SDLC is transfer |
| 12 | GitHub Spec Kit `spec-driven.md` @ `09b99f35…` | First-party doctrine | commit 2026 | GitHub blob | Spec primary; code serves/generated; early gen need not be “complete”; production feedback updates specs | **Verified** raw content | Doctrine, not outcome evidence |
| 13 | Klein et al., seL4 | SOSP | 2009 | DOI 10.1145/1629575.1629596 | Machine-checked refinement under assumptions; spec may not match user expectation | Map-pinpointed | Exceptional microkernel |
| 14 | Parnas & Clements, “Fake It” | IEEE TSE | 1986 | DOI 10.1109/TSE.1986.6312940 | Cannot design perfectly rationally; still document as if | Map-pinpointed | **Disconfirms pure anti-spec** |
| 15 | Nuseibeh & Easterbrook RE roadmap | ICSE | 2000 | DOI 10.1145/336512.336523 | RE interleaved/iterative; goals tacit/conflicting | Map-pinpointed | Synthesis not RCT |
| 16 | FAA AC 20-115D | Advisory | 2017 | faa.gov AC PDF | DO-178C acceptable **not exclusive**; not a regulation | Map-pinpointed | Applicability-specific |
| 17 | Méndez Fernández et al. NaPiRE | EMSE | 2016/17 | DOI 10.1007/s10664-016-9451-7 | Incomplete/hidden RE problems frequent in survey | Map-pinpointed | Self-report, not method comparison |
| 18 | OpenInference spec @ `a1392c50…` | Spec commit | 2026-07-25 | Arize GitHub | OTel conventions for LLM/agent/tool spans | Map-pinpointed | Instrumented data only |

### Serious disconfirming / boundary sources (≥3)

| # | Source | Why disconfirming or narrowing |
|---|---|---|
| D1 | **Parnas & Clements + Meyer + seL4 + AWS TLA+** | Show that explicit specs/contracts/models remain high-value; defeat “specifications obsolete” |
| D2 | **Bainbridge ironies + Elish crumple zones + EU AI Act Art. 14** | Show that sparse human oversight can **worsen** skill, awareness, and accountability—directly threatening AF-H1 sparse steering |
| D3 | **Perry et al. + Greshake et al.** | Show security regressions and tool-mediated remote influence; threaten any velocity-first agent-first reading |
| D4 | **METR external validity / messiness / auto-scoring limits** | Disconfirm naive transfer from horizon growth to reliable enterprise autonomy |
| D5 | **GitHub Spec Kit iteration/feedback clauses** | Disconfirm attributing frozen prior completeness to modern SDD (corpus already notes this; must stay) |

### Candidates (not claim support until inspected/mapped)

- Woods & Hollnagel, *Joint Cognitive Systems* (DOI 10.1201/9781420005684) — constitutive for symbiotic teaming claims.
- Amershi et al., Guidelines for Human-AI Interaction (CHI 2019).
- Parasuraman et al. automation levels (IEEE SMC 2000) — already inferred in ledger.
- Hall, “Seven Myths of Formal Methods.”
- OWASP LLM Top 10 — community taxonomy; useful threat checklist, not prevalence.
- ISO/IEC 42001, ISO 26262, IEC 62304 — **licensed text required** for clause claims.
- Leveson *Engineering a Safer World* — STAMP/STPA for correlated system accidents.
- Supply-chain / dependency confusion literature (e.g., package typosquatting) for agent package installs.

### Inaccessible / blocked

| Source | Status |
|---|---|
| Seto et al. Simplex ACC 1998 full text (AF-S11) | **BLOCKED** — metadata only; author PS dead |
| DO-178C / ISO 26262 / IEC 62304 full obligations | **LICENSED** |
| METR live blog exact “>16h unreliable” wording | **DYNAMIC** — correctly excluded from release-stable evidence |

---

## E. Benchmark and methods audit

### What the repo gets right

- Explicit FAIL rows: no L5/L6 readiness, no horizon-as-reliability, no provenance-as-safety (map lines 1083–1091; 1150–1158).
- SWE-bench historical bounding; scaffold sensitivity via SWE-agent.
- METR horizon defined as human-duration × success probability, not unsupervised wall-clock (Paper I 590; live METR abstract/§6).
- Protocol forbids speed overriding protected outcomes; ITT; equal-compute for AF5; severe-tail suspension (protocol §§6,9,10).
- AgentCoder correctly labeled unreviewed preprint with generated-test non-independence (map BS-S15; Paper II 817).

### Residual methods risks (security-relevant)

| Risk | Current state | Required treatment |
|---|---|---|
| **Construct validity** | T1–T4 strata help | T1/T2 cannot clear T3/T4; say so in abstracts |
| **Contamination** | LiveCodeBench cited | Still not repository maintenance |
| **Pass@k / retries / tool budgets** | Protocol equalizes | Papers must never compare unequal scaffolds as pure model progress |
| **Hidden human labor** | Fidelity >50% rules | Require logging of unlogged human salvage |
| **Oracle gaming** | Hidden independent oracle for task success | Security oracles need **held-out adversarial** suites agents cannot train on |
| **Evaluator collusion** | Independence vector registered | Run **adversarial correlated-error probes** as primary AF5 outcome |
| **Temporal instability** | Version freeze of systems | Date-stamp every claim; leaderboards are not evidence |
| **Selection / vendor subsets** | Devin subset correctly limited in ledger | Keep excluded from paper claims |
| **Auto-scoring bias** | METR admits reduction of value judgments | Matches enterprise “messy” work poorly—**disconfirming for transfer** |
| **Preregistration completeness** | Template only | No confirmatory retain/reject until Threshold Registry frozen |

**Security methods addendum:** AF5 must measure not only detection rate but **false assurance rate**—cases where nested review certifies a change that later fails security oracle. CMER is necessary but not sufficient; add **adversarial shared-prompt contamination tests**.

---

## F. Governance / accountability / security audit

### Authority and meaningful control

Paper I’s seven-way authority split (lines 610–620) is a genuine improvement over scalar “L5.” Definition of meaningful human authority (lines 580–580) and independent assurance (582) are sound.

**Gaps:**

1. **Decision-window timing** not operationalized for machine-speed actions (EU Art. 14 requires halt/override capability while system is in use).
2. **Who holds break-glass** must be independent of the executing agent identity and of the same model process tree.
3. **Normative vs technical** boundary is admitted revisable (line 678) but no procedure for contested classification under time pressure.

### Liability / moral crumple zones

Elish (verified): responsibility can be misattributed to the nearest human with limited control. Paper I lines 669–670 start this conversation; README “ownership of residual risk” (line 174) still invites crumple-zone design if the owner is a night-shift approver.

**Required:** explicit multi-party responsibility mapping aligned to control, not proximity.

### Affected publics / labor / deskilling / environment

Nearly absent. Bainbridge predicts deskilling when humans only handle exceptions. Agent-first must measure:

- maintainer skill atrophy;
- junior pipeline collapse;
- energy/compute cost per accepted change (protocol TC includes compute but papers do not discuss environment);
- downstream user harm from silent security regressions.

### Privacy / security / incident response

| Control area | Present? | Gap |
|---|---|---|
| Indirect PI | Yes (Greshake) | Expand to issue trackers, deps, logs, web tools as continuous untrusted channels |
| Least privilege | Named | No identity model (per-agent ephemeral credentials, short TTL, network deny-by-default) |
| Supply chain | SLSA provenance | No policy for agent-initiated dependency adds / lockfile mutation |
| Observability | OpenInference | Self-emitted spans are **attacker-writable** if agent controls runtime |
| Incident response | Recovery authority named | No runbook for **agent herd failure** (mass correlated bad deploys) |
| Contestation | Weak | Users/affected parties lack challenge path for automated decisions |
| Auditability | Intent→evidence links | Integrity-protected, append-only, non-agent-controlled audit store missing |
| Circuit breakers | Protocol sentinels | Not paper-level architecture requirement |

### Correlated assurance failure (lead concern)

The repository correctly states “a second invocation of the same model is not independent” (Paper I line 582). That sentence is the intellectual core of the security critique. It is **under-enforced** in the constructive architecture:

- Nested loop step 4 (“independent evaluators where suitable”) lacks hard independence criteria in the paper body.
- No requirement that release gate refuse when independence vector is incomplete.
- No treatment of **strategic collusion** (agents optimizing shared reward or shared review rubric).
- No treatment of **deceptive compliance** (producing green tests + clean traces while violating intent).

Until AF5-style independence is both engineered and measured, “agent teams evaluate one another” is a **common-mode amplifier**, not a control.

---

## G. Repaired wording blocks

### README thesis (replace lines 178–180)

> `FRONTIER PROPOSITION` A candidate next-generation SDLC allocates most **bounded technical execution** to agent systems that meet explicit, stratum-specific capability, security, and assurance thresholds, while designated human institutions retain authority over goals, constraints, deployment boundaries, exceptions, and residual-risk acceptance. Whether this arrangement outperforms human-led or continuously supervised alternatives is an empirical question to be decided per task class—not a forecast of inevitable adoption.

### Paper I abstract closing (tighten)

> Agent-first delivery is a **conditional frontier proposition**. Present coding benchmarks and early assistant studies support only system-dependent, scaffold-bound measurement of narrow tasks; they do **not** establish enterprise autonomy, independent multi-agent assurance, or safe credentialed tool use. Nested review is admissible only where independence is measured and common-mode escape is bounded.

### Paper I nested assurance (replace §7 frontier sentence)

> `FRONTIER PROPOSITION` Nested review may replace some routine human technical review only if (i) the independence vector (model lineage, prompts/context, tools/permissions, implementation team, test generation, incentives) is registered, (ii) common-mode escape rate (CMER) and false-assurance rate pass frozen caps under adversarial probes, and (iii) humans or automatic break-glass retain enforceable pause/reject/rollback inside the decision window. Shared-model re-invocation is **not** independent assurance.

### Residual risk (replace soft “humans own residual risk”)

> Responsibility for residual risk is allocated among natural and legal persons according to **authority, knowledge, and effective control**, including vendors, deployers, control designers, operators, and assurance providers. A human who can only click “approve” without timely evidence and enforceable veto is not a risk owner; that arrangement is a moral crumple zone and fails meaningful-control criteria.

### Paper II target (keep; minor security add)

Keep the dual doctrine (limiting case + specification-as-primary-controller). Add:

> Living layered artifacts are not automatically safer. They must be tested for **unauthorized intent mutation**, evidence concealment, and evaluator gaming—failure modes that a frozen, reviewed specification can make harder even when costly.

### Runtime assurance disclaimer (Paper I §6.3)

> `EVIDENCE` SSDF recommends secure-development outcomes; SLSA provenance records selected production metadata; OpenInference standardizes selected instrumented spans. **None** of these establishes semantic correctness, complete reconstruction, or resistance to agent-generated deceptive telemetry. Treat them as necessary but non-sufficient reconstruction controls.

### Security threat model block (new, to insert)

> `INFORMED HYPOTHESIS` For tool-using delivery agents, the unit of compromise is the joint system of model, scaffold, credentials, tools, memory, network, and evaluators. Untrusted content in repositories, issues, dependencies, logs, and web tools is a remote control surface. Absent least privilege, short-lived credentials, egress control, dependency admission control, and non-agent-controlled audit, agent-first execution increases expected loss rate under adversarial content.

---

## H. Internal contradiction and source-attribution audit

| Issue | Locations | Disposition |
|---|---|---|
| README forecast vs Paper I conditional thesis | README 178–180 vs Paper I 549–555 | **Contradiction of tone** — repair README |
| L5/partial-L6 used but not standard | README 216–216; USER-CONTEXT 138 | Provisional shorthand OK if every use defines properties (autonomy, authority, supervision, persistence, escalation) |
| OpenAlex “evidence” file with only 429s | openalex-evidence.json; README 517 | **Correctly demoted** — keep FAIL record |
| Validation says QUALIFY drafting / STOP preprint | validation 1838; adversarial 930 | **Consistent** with this verdict |
| Fresh-context “repaired” findings 1,2,5–10; 3–4 advanced | adversarial 1010–1028 | Substantially true in current text; **independence measurement still paper-thin** |
| Doctrine corpus blocks frozen-completeness attribution | corpus 1202–1210; Paper II 732–740 | **Consistent and important** — do not regress |
| AF-S11 excluded yet Simplex conceptual desire remains | Paper I 662; map 1068 | OK if no evidence bridge |
| Ledger METR “REPLACE_SOURCE” vs maps using arXiv v4 | ledger 1304–1305; maps 1051, 1697 | Maps win if live-page numbers stay out — **consistent after 2026-07-30 update** |
| Paper I cites METR blog 2026-01-29 for 16h | Paper I line 590 | **Tension** with map exclusion of live-page threshold — demote or re-pin to immutable commit only |
| “Independent assurance” defined vs nested loop “where suitable” | Paper I 582 vs 655 | Softening clause can launder non-independence — harden |
| AgentCoder as role separation vs independence | Paper II 817–819 | Correctly denied as independent assurance |
| Protocol claims capability of losing vs papers’ persuasive architecture tone | protocol 1500–1504 vs Paper I §6–7 constructive voice | Acceptable if labels stay FRONTIER; watch conclusions |

**Source-attribution risks fixed well:** modern SDD not caricatured as frozen completeness (corpus synthesis lines 1196–1210).  
**Source-attribution risks remaining:** seL4/TLA+ used correctly as steelman, not opponent straw; ensure critiques of “prose specs” never smear formal methods.

**Self-citation hygiene:** evidence-admissibility ledger must never be cited as scholarly evidence (ledger line 1384).

---

## I. Strongest opposing position (steelman)

**Opposing thesis:** For consequential software delivery, the correct agent-era response is **more** rigorous specification-as-primary-controller practice—plus stronger human gates—not agent-first sparse steering.

1. **Unreliable generators need tighter oracles.** As agent throughput rises, the cost of a wrong action falls on production. Executable specs, contracts, tests, and approved interfaces are the only scalable filters (Meyer; OpenAPI-style interfaces; CI oracles). GitHub Spec Kit’s own claim that specs must be “precise, complete, and unambiguous enough to generate working systems” is a **capacity constraint on agents**, not a human vanity project.

2. **Living multi-layer artifacts expand the attack surface.** Intent registers, blueprints, and agent-written traces can be poisoned by the same agents that execute changes. A reviewed, version-pinned specification with formal change control is harder to silently rewrite than a “living intent” object updated from runtime proposals.

3. **Sparse human oversight reproduces ironies of automation.** Bainbridge: humans who only handle exceptions lose skill exactly when rare failure arrives. Elish: the residual human becomes a moral crumple zone. EU AI Act Art. 14 demands **effective** oversight and automation-bias awareness—not ceremonial residual-risk ownership after the agent already acted.

4. **Independence is rare and expensive.** Nested agents sharing model families and tools will correlate errors. Traditional independent V&V, diverse tools, and human adversarial review remain the proven pattern for high-consequence software (seL4 assumptions culture; DO-178C process evidence via FAA recognition of acceptable means).

5. **Benchmark horizons do not buy enterprise autonomy.** METR’s own external-validity discussion (auto-scoring, messiness, other agents, high reliability) undercuts transfer. Perry shows security confidence can rise while security falls. Therefore default should be **continuous supervision** until independence, containment, and security oracles are demonstrated—not strategic steering as the principal arm.

6. **Prior completeness is often the right objective for interfaces and hazards**, even if product intent is evolutionary. Parnas & Clements defend “faking” rational documentation precisely because organizations need review, testing, and turnover insurance—agent speed increases, not decreases, those needs.

Under this steelman, Paper II’s layered LG is at best a **variant of strong iterative/spec-anchored practice (IS)**, and Paper I’s agent-first principal arm is an unjustified privilege expansion.

**What would move a fair opponent:** preregistered AF6/AF5 wins on protected outcomes including security regression and CMER under adversarial content, with effective human/automatic halt, without crumple-zone liability.

---

## J. Residual uncertainty and prioritized research plan

### Residual uncertainty (honest)

1. Whether measured coding-agent horizons will generalize to messy multi-party enterprise work (METR limitation—**verified**).
2. Whether any practical independence engineering can make multi-agent review more than correlated theater.
3. Whether LG is operationally distinct from high-quality IS under blinded assessors (BS5 distinctiveness).
4. Magnitude of deskilling / awareness loss under sparse steering (AF3)—currently transfer from HRI/automation literature.
5. Legal classification of enterprise coding agents under high-risk AI regimes—jurisdiction-specific.
6. Environmental and labor distributional costs—unmeasured.
7. Adversarial robustness of provenance/telemetry when the agent is inside the production path.

### Prioritized research plan (security-weighted)

| Priority | Work item | Purpose | Gate |
|---|---|---|---|
| **P0** | Publish license + citation metadata | Legal/scholarly hygiene | Before public “research program” framing |
| **P0** | Rewrite README forecast; align all L5/L6 definitions | Remove overclaim | Pre-preprint |
| **P0** | Agent Delivery Threat Model + circuit-breaker architecture section | Fill R1–R5 | Pre-preprint |
| **P1** | Independence measurement pilot: shared vs diverse evaluators; report CMER + false-assurance under prompt-injected repos | Falsify nested assurance | AF5 exploratory |
| **P1** | Adversarial content suite (malicious issues, README, deps, logs) with tool-using agents | Bound R2 | Security NI metrics |
| **P1** | Freeze Threshold Registry for one primary stratum (likely T2 sandbox) | Enable confirmatory language | Before any retain claim |
| **P2** | LG vs IS blinded distinctiveness + unauthorized-drift attack study | BS5 | Pre-Paper II strong claims |
| **P2** | Systematic literature search replacing OpenAlex 429 failure; map Bainbridge/Elish/Woods/Leveson/Amershi | Constitutive lanes | Evidence review status |
| **P2** | Meaningful-control instrument pilot (state, rationale, hazards, veto) timed against agent action rate | AF3 + Art. 14 style duties | |
| **P3** | T3 shadow-deploy security/incident exercises; never T4 live without separate authorization | Protocol compliance | |
| **P3** | Labor/deskilling and energy cost measurement in TC | Affected publics | |
| **P3** | AF-S11 full-text recovery or permanent delete of Simplex analogy | Source integrity | |

### Release decision rule (this review)

- **Internal working draft:** allowed now, with current labels.
- **Public preprint:** only after P0 complete, independence/threat-model sections land, README repaired, and independent scholarly/method review occurs.
- **Any “agent-first superior” empirical claim:** only after Threshold Registry + preregistered analysis code + protected-outcome NI including security and CMER.

---

### Bottom line (security lens)

The repository is a carefully self-constrained research program that already rejects the most naive agent-hype claims. Its remaining release blockers are not citation hygiene alone; they are **assurance independence, adversarial falsification of nested review, credentialed tool risk at machine speed, and non-ceremonial human authority**. Until those are designed as fail-closed controls and put under preregistered test, “agent-first, human-second” is a frontier architecture sketch that can fail in the most correlated, deceptive, and high-speed ways software delivery can fail.
