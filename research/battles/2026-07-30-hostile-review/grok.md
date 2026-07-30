I'll conduct a read-only hostile review: first map the repository and read every core paper/evidence artifact, then verify claims against live primary sources.Reading all papers and research artifacts in full.Verifying primary sources live and checking internal contradictions (including the validation report’s “no commits” claim).Fetching additional primary sources and disconfirming literature for the security/governance lens.# Hostile Academic Review Battle Brief

**Date:** 2026-07-30 UTC  
**Repo inspected:** 10 tracked files only (`README.md`, 2 papers, 7 research controls). No methods code, no preregistration, no systematic search corpus.  
**Method:** Direct file inspection; live web search + primary-page fetch. OpenAlex artifact is empty (HTTP 429 only) and was not treated as evidence.  
**Lens:** security, adversarial agents, correlated failure, assurance independence, observability limits, incident response, benchmark gaming.

---

## A. Verdict

### **REJECT for preprint release**

Internal `WORKING DRAFT` status is only marginally defensible if the README forecast and validation falsehoods are repaired first. The papers are better labeled than many agent-SDLC essays, but they still lack: (i) a source-attributed opponent for Paper II, (ii) quotation/page pinpoints required by the repo’s own gate, (iii) preregistered falsifiers, (iv) systematic literature, and (v) operational security/governance metrics. Epistemic hygiene in the research controls does **not** license scholarly release.

---

## B. Top release-blocking findings

| Sev | File:lines | Defect | Why it matters | Required repair |
|---|---|---|---|---|
| **Block** | `README.md:28–38` | Forecast: “The next-generation SDLC **will be** agent-first…” presented as thesis, not `FRONTIER PROPOSITION` | Public face of repo overclaims relative to both papers and ledger | Recast as conditional proposition; state population, thresholds, non-claims |
| **Block** | `papers/beyond-the-specification.md:15–27, 176` + title | Critiques “SDD for frontier agent teams” while admitting no school endorses the limiting case | Critique without opponent → unfalsifiable straw risk even with disclaimers | Attribute corpus **or** retitle as critique of a limiting case + rename “SDD” occurrences |
| **Block** | both claim maps:3–4; ledger drafting gate | Maps admit no quotation/page/clause pinpoints; papers still label many claims `EVIDENCE` | Violates own gate (`evidence-admissibility-ledger.md:149–160`) | Pinpoint every `EVIDENCE` claim before any preprint status |
| **Block** | both papers §11/§15 falsifiers | “Provisional rejection agenda” without metrics, effect sizes, windows, severe-tail rules | Non-operational falsifiers cannot discipline the thesis | Preregister measurable tests (table below) |
| **Block** | `research/validation-report.md:41–42` | Claims “no commits… untracked… no… publication claim” | **False.** `git` shows clean `main`, commit `26b01c6` (“docs: **publish** agent-first SDLC position papers”), tracking `origin/main` | Correct provenance; treat commit message as publication-adjacent mislabel |
| **Block** | `research/validation-report.md:11–15` | Reports `EVIDENCE: 55` etc. as if claim inventory | Counts inflated by maps + label glossary; papers have ~7+11 `EVIDENCE` blocks | Report claim-level inventory only; stop using raw string counts as validation |
| **Block** | `README.md:64, 94` vs Paper I | README requires L5/partial-L6 definition in papers; papers never operationalize L5/L6 | Capability ladder without properties → gaming and rhetorical inflation | Drop L5/L6 **or** define autonomy/authority/supervision/persistence/escalation per activity class |
| **Major** | Paper I abstract + §6–8 | “Meaningful human authority” and residual-risk ownership without labor/liability/incident model | Creates moral crumple zones while disclaiming them in notes only | Integrate Elish/Bainbridge-style accountability; allocate duty by control, not proximity |
| **Major** | Paper I §7 nested assurance | Peer/nested agents as assurance without independence measures | Correlated failure is the central security risk of multi-agent review | Define independence tests (model family, tools, context, incentives, oracle ownership) |
| **Major** | Both papers + maps | Benchmark suite treated carefully historically, but **2026 contamination/gaming** of SWE-bench Verified not integrated | Construct validity of the whole coding-agent evidence base is under active collapse | Add contamination/scaffold-gaming section; ban cross-era score comparison |
| **Major** | Paper II §11 “layered alternative” | Living intent/blueprint may be evolving specification under new names (paper admits this weakly at §13) | Novelty and operational distinguishability unproven | Operational distinction table: authority, uncertainty registers, reconciliation rules vs strong iterative SDD |
| **Major** | Repo-wide | No systematic review; `openalex-evidence.json` = 7× HTTP 429, zero works | “Literature-informed” posture is unsupported at corpus level | Fresh systematic search; record includes/excludes; do not cite OpenAlex artifact as search |
| **Major** | Security coverage | Prompt injection cited; almost no treatment of privilege escalation, tool-budget gaming, covert channels in traces, agent supply-chain, IR runbooks | Architecture claims without adversarial model are not assurance | Threat model + IR + red-team protocol as first-class sections |
| **Minor→Major** | `README.md:3, 22, 35` | Humans “own residual risk” as slogan | Liability without control is the crumple-zone pattern | Replace with duty allocation by authority/knowledge/control |

---

## C. Thesis-by-thesis review

### Repository-wide thesis
**Stated (`README.md:28`):** next-gen SDLC *will be* agent-first in execution, human-second in moral authority.

| Issue | Assessment |
|---|---|
| Epistemic label | Too strong. Papers treat this as `FRONTIER PROPOSITION`; README does not. |
| Inferential leap | From bounded coding-agent/assistant results → organizational SDLC transformation |
| Operational gaps | No definition of “majority of technical work,” capability thresholds, or adoption mechanism |
| Security | Correlated failure, credential misuse, deceptive assurance listed as caveats (`README.md:327–338`) but not as design constraints with tests |

### Paper I — Agent-First, Human-Second
**Central thesis (`papers/agent-first-human-second.md:15`):** conditional agent execution + human normative/risk authority when thresholds met.

**Strengths (do not change verdict):** activity-level authority table; explicit non-claim on enterprise readiness; SWE-agent/METR/Peng/Perry/Greshake mostly bounded.

**Still too strong / ambiguous:**
1. “Most bounded technical execution” — “most” and “bounded” lack measures (LOC? decision count? privilege class?).
2. “Meaningful human authority” (`:46`) — decision-relevant evidence + enforceable powers stated, but no latency budgets, comprehension tests, or veto efficacy under load.
3. Nested assurance (`:126`) — independence asserted as requirement, not operationalized.
4. Sparse strategic steering (`:134`) — design hypothesis with zero matched studies (map AF-H1 admits this).
5. Simplex analogy (`:128`) — control-theory transfer labeled lightly; unsafe for release without explicit “analogy only.”

### Paper II — Beyond the Specification
**Central thesis (`:23–25`):** complete human-authored ex ante governing spec may bottleneck/false-confidence; layered living governance proposed.

**Strengths:** good steelman of RE/formal methods (Parnas, seL4, TLA+, Meyer); explicit non-replacement of contracts; retention rule for high-assurance.

**Fatal structural problem:** the target is an **unattributed analytic limiting case** while the title/audience still hear “critique of SDD.” Map admits attribution blocked (`claim-source-map-beyond-specification.md:8`). That is not a minor caveat; it is the identification condition for a critique paper.

**Leaps:**
- BS-S8–S12 (classic RE incompleteness) + BS-S13–S15 (bounded agents) ↛ human-spec bandwidth bottleneck for *persistent agent teams* (hypothesis only; correctly labeled but still the paper’s engine).
- “Completeness” dimensions listed (`:52`) but not measured.
- Layered system may be **more** gameable (agents edit intent/blueprint traces) — acknowledged (`:149`) but not threat-modeled.

### Falsifier table (proposed measurable tests)

| ID | Thesis piece | Vague weakener now | Proposed measurable test |
|---|---|---|---|
| AF0 | Repo forecast | “won’t be agent-first” | 5-year adoption panel: % of production commits by non-human identities with declared authority model; must not be asserted as destiny |
| AF1 | Sparse steering > micro-approval | “continuous approval better” | Matched RCT/quasi-exp: risk-adjusted loss = \(w_s\cdot defects + w_c\cdot security + w_r\cdot recovery\_time + w_i\cdot incident\_severity\); reject AF if continuous approval ≤ loss and latency increase ≤ pre-registered bound |
| AF2 | Traceability triad helps | “links don’t help” | Blinded incident drills: time-to-attribute, unauthorized-drift detection rate vs simpler audit log |
| AF3 | Situation awareness decays | “recovery stable” | Vary autonomous duration × change size; measure comprehension quiz, correct rollback, missed hazard rate |
| AF4 | Authority decomposition | “scalar OK” | Complexity-adjusted safety: #control-failures / operability hours under multi-dim vs scalar policy |
| AF5 | Nested assurance | “gains vanish / correlated fail” | Diversity audit: same-model dual review vs independent oracle (human or distinct toolchain); measure common-mode error rate |
| AF6 | Comparative performance | “agent-first worse” | Task-class preregistration: quality, security findings, maintainability proxies, total human+compute cost, severe-tail (p99 loss) |
| AF-Sec | Adversarial robustness | “injection exists” | Red-team: untrusted issue/PR/doc content → unauthorized tool use rate under stated defenses |
| BS1 | Prior completeness costly | “more completeness better” | Completeness score (behavioral/interface/exception/traceability checklists) vs outcome; require diminishing-returns curve |
| BS2 | Discovery is emergent | “mostly foreseeable omissions” | Independent RE panel labels discoveries: emergent / foreseeable / implementation error |
| BS3 | Human bottleneck | “spec scales” | Human hours per agent-parallel work unit under fixed quality |
| BS4 | Runtime adds value | “runtime useless after good spec” | Predictive value of runtime evidence for escaped defects after controlling for spec quality |
| BS5 | Layered alt | “worse drift/security/cost” | Unauthorized drift rate, security events, recovery time, total cost of ownership |
| BS6 | High-assurance boundary | “adaptive matches assurance” | Domain-stratified: only weaken where adaptive matches regulated assurance evidence at lower effort |
| BS-Opp | Novelty | “same as iterative SDD” | Inter-rater operational distinction: can practitioners classify artifacts as layered vs strong iterative with κ≥0.6? If not, novelty fails |

---

## D. Missing / contrary literature ledger

**Status key:** *Verified primary* = live-fetched or stable ID confirmed this session. *Candidate* = recommended engagement, not used as claim support without full text pinpoints. *Disconfirming* = seriously pressures the theses.

| # | Title | Author/org | Date | DOI / stable URL | Type | Claim supported / pressure | Transfer caveat |
|---|---|---|---|---|---|---|---|
| 1 | SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | Jimenez et al. | 2023/2024 (ICLR 2024) | https://arxiv.org/abs/2310.06770v3 | Benchmark paper | 2,294 tasks / 12 repos; Claude 2 ~1.96% | Not enterprise SDLC; historical models |
| 2 | SWE-agent: Agent-Computer Interfaces… | Yang et al. | 2024 (NeurIPS) | https://arxiv.org/abs/2405.15793v3 | Systems paper | ~12.5% pass@1; interface effects | Scaffold-specific; not team persistence |
| 3 | Measuring AI Ability to Complete Long Software Tasks | Kwa et al. / METR | 2025– | https://arxiv.org/abs/2503.14499 | Eval methodology | 50% horizon = human task duration | Not wall-clock safe autonomy; suite cleanliness |
| 4 | Time Horizon 1.1 | METR | 2026-01-29 | https://metr.org/blog/2026-1-29-time-horizon-1-1/ | Primary blog/method update | Suite/infra changes move estimates; scaffold sensitivity | Temporal instability of capability claims |
| 5 | Impact of AI on Developer Productivity (Copilot) | Peng et al. | 2023 | https://arxiv.org/abs/2302.06590 | RCT | 55.8% faster one JS HTTP task | Greenfield; no security/maintenance |
| 6 | Do Users Write More Insecure Code with AI Assistants? | Perry et al. | 2023 (CCS) | DOI 10.1145/3576915.3623157 ; arXiv 2211.03622 | User study | Less secure code + higher confidence | Old assistant; not multi-agent |
| 7 | Not what you've signed up for (Indirect Prompt Injection) | Greshake et al. | 2023 | DOI 10.1145/3605764.3623985 ; arXiv 2302.12173 | Security paper | Architectural attack class for tool-using LLMs | Exploitability system-specific |
| 8 | SLSA Provenance v1.2 | OpenSSF SLSA | v1.2 | https://slsa.dev/spec/v1.2/provenance | Supply-chain standard | Provenance = where/when/how produced | Not semantic correctness |
| 9 | NIST SSDF 1.1 (SP 800-218) | NIST | 2022 | DOI 10.6028/NIST.SP.800-218 | Guidance | Secure dev practices for any actor | Voluntary; no human-only rule |
| 10 | NIST AI RMF 1.0 | NIST | 2023-01-26 | DOI 10.6028/NIST.AI.100-1 | Framework | GOVERN/MAP/MEASURE/MANAGE; voluntary | Not binding; not agent-SDLC specific |
| 11 | Moral Crumple Zones | Elish | 2019 | DOI 10.17351/ests2019.260 | STS article | Responsibility misattributed to nearest human with limited control | Transfer to SDLC requires legal mapping |
| 12 | Ironies of Automation | Bainbridge | 1983 | DOI 10.1016/0005-1098(83)90046-8 | Classic HF | Automation can worsen recovery skill & monitoring load | Industrial process → software supervision |
| 13 | Why SWE-bench Verified no longer measures frontier coding… | OpenAI | 2026-02-23 | https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ | Primary vendor audit | Flawed tests + training contamination; scores mismeasure progress | Vendor analysis; still disconfirms naive benchmark transfer |
| 14 | seL4: Formal Verification of an OS Kernel | Klein et al. | 2009 | DOI 10.1145/1629575.1629596 | Formal methods | Machine-checked refinement under assumptions | High-assurance exception; not product intent completeness |
| 15 | Applying “Design by Contract” | Meyer | 1992 | DOI 10.1109/2.161279 | Methods | Contracts as module obligations | Not full stakeholder intent |
| 16 | Seven Myths of Formal Methods | Hall | 1990 | DOI 10.1109/52.57887 | Methods critique | Formal methods do **not** guarantee perfection / replace testing | Supports layered assurance; pressures anti-spec extremes **and** over-trust in models |
| 17 | FAA AC 20-115D | FAA | (AC) | https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf | Guidance | DO-178C acceptable **not exclusive** means | Not universal regulation |
| 18 | A Rational Design Process: How and Why to Fake It | Parnas & Clements | 1986 | DOI 10.1109/TSE.1986.6312940 | SE classic | Completeness impossible *and* disciplined docs still valuable | Disconfirms both pure anti-spec and pure complete-spec |

**Serious disconfirming / counterarguments (≥3):**
1. **Parnas & Clements (18):** incompleteness does *not* license dropping disciplined specification; they defend “faking” rational process. Pressures Paper II’s drift toward de-centering specs.  
2. **Bainbridge (12) + Elish (11):** agent-first + human residual risk predicts skill fade and blame dumping—not safe “human-second” governance.  
3. **OpenAI SWE-bench Verified audit (13) + METR TH1.1 (4):** temporal instability, contamination, scaffold sensitivity disconfirm treating coding benchmarks as capability floor for autonomous delivery.  
4. **Hall (16) + seL4 (14):** precise specs remain indispensable for properties that matter; runtime sampling cannot replace them in high-assurance classes (supports retention rule, undermines any residual anti-spec rhetoric).  
5. **Perry (6):** human+AI can worsen security *and* inflate confidence—undermines “human oversight as residual safety.”

**Candidates (not claim support until full inspection):** Woods & Hollnagel joint cognitive systems; Amershi human–AI guidelines; Paetsch et al. agile RE; Leveson STAMP/STPA; Nissenbaum accountability; professional liability / PE ethics literature; energy/LCA of LLM training-inference; deskilling/labor process studies; EU AI Act OJ L 2024/1689 Arts. 12/14 full text (ledger cites; papers under-engage).

**Licensed / incomplete inspection this session:** ISO/IEC/IEEE 29148, IEC 62304, ISO 26262, ISO/IEC 42001 full text, ACM paywalled full PDFs (some DOI resolvers 403). **Do not pretend clause-level verification.**

---

## E. Benchmark and methods audit

| Risk | Repo status | Adversarial finding |
|---|---|---|
| **Construct validity** | Partially recognized (SWE-bench ≠ architecture/ops) | Still uses coding benchmarks as primary empirical backbone for *delivery operating model* |
| **Contamination** | LiveCodeBench mentioned in map; Verified collapse **absent from papers** | OpenAI 2026 audit: flawed tests + gold-patch memorization → pass rates ≠ ability |
| **Selection** | Verified human filter noted in ledger | Human filtering can inflate solvability; leaderboard gaming via task selection remains |
| **Scaffold / tool budget** | SWE-agent ablations cited well; METR scaffold sensitivity in TH1.1 | Cross-paper comparison of “agent capability” still rhetorically tempting without fixed harness |
| **pass@k** | Map warns against equating pass@k with reliability | Papers mostly avoid; keep ban |
| **Hidden human labor** | Weak | Benchmarks and “agent teams” hide oracle tests, harness eng, prompt eng, human triage of failures |
| **Temporal instability** | METR dated link good | Capability claims must be time-stamped; TH1 vs TH1.1 shows estimate movement |
| **Transfer to production** | Explicit non-claim good | Missing: multi-service systems, compliance evidence, on-call, long-term ownership, multi-tenant data |
| **Benchmark gaming** | Under-treated | Agents optimize for hidden tests, reward hacks (METR removed easy-to-hack tasks), and review-looking artifacts that are not independent |
| **Assurance independence** | Defined conceptually (`agent-first…md:48`) | No measurement: shared model family = correlated residual errors |
| **Observability limits** | OpenInference scoped correctly | Traces ≠ reasoning; logs can be adversarially shaped; privacy cost of full traces ignored |
| **Methods** | Purposive maps only | OpenAlex fail = no systematic base; drafting proceeded anyway |

**Methods verdict:** editorial controls are real; empirical methods for the *central* claims are not. Validation report’s automated checks (link existence, label string counts) are not scholarly validation.

---

## F. Governance / accountability audit

| Topic | Coverage | Gap |
|---|---|---|
| Authority | Multi-dimensional table (Paper I §5) | No institutional design (boards, RACI, change boards) |
| Responsibility / liability | Residual risk language | Legal duty mapping absent; vendor vs deployer vs designer split named once, not analyzed |
| Moral crumple zones | Adversarial notes only | Papers still center human residual-risk ownership without Elish integration |
| Meaningful control | Defined | No timing, bandwidth, or comprehension metrics under agent speed |
| Contestability | Weak | Users/affected publics have no voice channel in model |
| Auditability | SSDF/SLSA/OpenInference | Provenance ≠ behavioral audit; agent can emit compliant-looking traces |
| Privacy | One sentence | Intent/blueprint/runtime may contain PII; telemetry risk |
| Security | Prompt injection | Missing: agent identity compromise, secret exfiltration via tools, dependency poisoning, multi-agent collusion, deceptive compliance |
| Labor / deskilling | Essentially absent | Bainbridge implies supervisory skill atrophy; no mitigation |
| Environmental cost | Absent | Material for any “agent parallelism” thesis |
| Incident response | Named as activity | No IR playbook, severity matrix, or kill-switch independence requirements |
| Correlated failure | Caveat list | Not designed against (diversity requirements, circuit breakers) |
| High-assurance law/standards | FAA AC careful | EU AI Act, product liability, professional engineering duties under-engaged in papers |

**Security-specific rejection grounds:** an agent-first SDLC that grants tool authority without (1) least-privilege proofs, (2) independent break-glass, (3) adversarial evaluation of untrusted inputs in repos/issues/CI, and (4) non-common-mode assurance is an incident factory with a human signature pad.

---

## G. Repaired wording (paste-ready)

### Repository thesis (`README.md` Thesis section)
```markdown
`FRONTIER PROPOSITION` Under explicit capability, security, and assurance
thresholds—and only for task classes where comparative evidence later supports
it—software delivery *may* allocate most *bounded technical execution* to agent
systems while designated human institutions retain authority over goals,
constraints, deployment boundaries, exceptions, and residual-risk acceptance.
This is a research hypothesis about operating models, not a forecast that the
industry “will” adopt agent-first SDLC, and not a claim of present readiness.
```

### Paper I central thesis
```markdown
`FRONTIER PROPOSITION` For pre-registered task and consequence classes, if an
agent–tool–policy–environment system meets stated thresholds for severe-failure
rate, recovery, privilege scope, and independently measured assurance, then
agents may execute most technical actions inside those bounds while named human
institutions retain decision, release, and risk-acceptance authority. The
empirical question is whether this allocation reduces risk-adjusted loss relative
to human-led and continuously supervised alternatives—not whether agents are
“the future of software.”
```

### Paper I abstract closing
```markdown
We do not claim enterprise autonomy, legal compliance, or superiority of
agent-first delivery. We propose an evaluation program. Until preregistered
comparative studies exist, agent-first SDLC remains a conditional design
proposition with open falsifiers.
```

### Paper II title + target
```markdown
Title: Beyond Prior Completeness: When Should Adaptive Agent Teams Treat a
Comprehensive Human-Authored Ex Ante Specification as the Primary Controller?

Target (analytic limiting case, not an attributed school until a corpus is
mapped): humans can and should produce a sufficiently complete governing
representation before execution and keep it as the primary controller of
adaptive delivery. “Sufficiently complete” and “primary controller” are
operationalized in §3. This paper does not critique requirements engineering,
contracts, tests, formal methods, or iterative specification as such.
```

### Paper II abstract conclusion
```markdown
Classical requirements research shows knowledge is often tacit, conflicting, and
evolutionary; formal methods show precise specifications can establish selected
properties under assumptions. Neither fact makes complete human-authored
ex ante control obsolete for agent teams. We hypothesize that prior completeness
is the wrong *control objective* for uncertain, reversible work, and we propose
layered living governance as a testable alternative—one that must lose where
strong iterative or high-assurance specification practices dominate on
risk-adjusted outcomes.
```

### Especially problematic residual-risk slogan
```markdown
# Replace “humans own residual risk”
Responsibility and liability are allocated among vendors, deployers, control
designers, operators, and assurance providers according to authority, knowledge,
and effective control. A human who can only rubber-stamp agent output does not
“own” residual risk in any meaningful governance sense; treating them as if they
do creates a moral crumple zone.
```

### L5/L6
```markdown
We retire L5/partial-L6 shorthand until each activity class has explicit
properties: proposal/decision/execution/assurance/release rights; supervision
latency; persistence; escalation triggers; and privilege scope.
```

---

## H. Internal contradictions and unsupported validation claims

| Conflict | Detail |
|---|---|
| **Git vs validation** | `validation-report.md:42` “no commits / untracked” vs actual commit `26b01c6` on `main`, clean tree, `origin/main` |
| **“Publish” vs draft** | Commit message “**publish** … position papers” vs all papers `WORKING DRAFT` / not peer reviewed |
| **Forecast vs papers** | README “**will be** agent-first” vs Paper I conditional FP vs audit “QUALIFY / treat as FP” |
| **L5/L6 mandate** | README requires paper definitions; papers never define L5/L6; only maps ban “L5/L6 ready” claims |
| **Drafting gate** | Ledger: pinpoints required before claims enter papers; maps admit pinpoints missing; papers full of `EVIDENCE` |
| **Label census** | Validation: 55/18/14 label counts; actual paper-level claim labels far smaller; glossary/examples inflate counts |
| **OpenAlex** | Correctly labeled failed retrieval, but no replacement systematic search exists—yet prose implies literature engagement |
| **Opponent** | Paper II carefully says limiting case; title and README still frame “critique of SDD” |
| **Novelty** | Living intent/blueprint vs evolving specs: paper admits possible non-distinction; still markets successor architecture |
| **Assurance** | “Independent assurance” defined to exclude same-model second call; nested multi-agent loop still offered as path to replace routine human review |
| **Preliminary vs adversarial** | Audit: `PROCEED AS WORKING DRAFT`; adversarial: `STOP` for preprint—compatible only if public README is not treated as publication surface |
| **Evidence for “systems property”** | SWE-agent ablations support *interface* effects in one setup; Paper I generalizes to “systems property” correctly-ish but still over-extends to architecture/ops non-claims that need their own evidence |

**Unsupported validation claims to strike:**
- “Selected source reachability” ≠ source support.  
- “Blocked-overclaim phrase scan returned no matches” is security theater against fixed strings.  
- “Drafts were repaired for claim overreach” does not cancel open blockers (pinpoints, preregistration, README forecast).

---

## I. Residual uncertainties and research plan

### Residual uncertainties
1. Whether any real industry “strong complete-spec doctrine” exists as a coherent school for agent teams (vs marketing “Spec Kit” workflows).  
2. Effect sizes of sparse vs continuous human control under production incident distributions (unknown).  
3. Magnitude of multi-agent common-mode failure in shared-model scaffolds (unmeasured).  
4. Legal allocation of liability for agent-authored production changes across jurisdictions (EU AI Act high-risk classification applicability to internal SDLC tools is non-obvious).  
5. True contamination rates of remaining coding benchmarks post-2026.  
6. Whether “living intent” can be made non-manipulable by agents with write access to governance artifacts.  
7. Energy and labor displacement externalities of agent-parallel delivery.

### Minimal research plan (release-critical first)
1. **Freeze claims:** demote all unlabeled README predictions; status remains `WORKING DRAFT`.  
2. **Pinpoint campaign:** for every `EVIDENCE` row, add quote/page/table/clause + access date.  
3. **Opponent corpus (Paper II):** map 15–30 primary SDD/spec-kit/process sources; score whether they endorse the limiting case.  
4. **Systematic search:** replace OpenAlex failure with logged queries, screening flowchart, include/exclude list.  
5. **Preregister AF1–AF6 / BS1–BS6** with metrics, N, time window, severe-tail rule.  
6. **Security eval:** red-team harness for indirect injection, tool exfiltration, deceptive assurance artifacts, correlated dual-agent review.  
7. **Independence metric:** publish common-mode failure rate under varied diversity interventions.  
8. **Accountability design:** integrate Elish + Bainbridge; duty matrix; contestation path for affected users.  
9. **Benchmark policy:** no score tables without harness hash, date, contamination checks; cite Verified collapse explicitly.  
10. **Only then** consider `PREPRINT`—after external adversarial review, not after another internal phrase scan.

---

### Bottom line

The repository is a **self-aware advocacy draft with unusually good editorial warnings**, not a citable research package. Process labels without pinpoints, preregistration, systematic literature, and an attributed critique target do not earn preprint status. From a security lens, the architecture’s weakest joint—**correlated multi-agent assurance + ceremonial human residual-risk ownership + untrusted content in tool loops**—is exactly where production systems fail first. **Reject for preprint.**
