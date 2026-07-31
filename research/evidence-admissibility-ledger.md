# Evidence Admissibility Ledger

**Repository:** Agent-NextGen SDLC  
**Ledger date:** 2026-07-31
**Status:** Working research control; not peer reviewed  
**Purpose:** Prevent raw agent research, vendor claims, stale benchmark figures, and claim-adjacent citations from entering publication drafts without explicit qualification.

**Control status:** Earlier-stage editorial ledger. Where wording conflicts, the five-CLI audited synthesis, source-pinpoint register, doctrine corpus, and operational protocol govern the current draft.

## Provenance

This ledger consolidates two independent hostile citation audits:

- SDD/anti-spec dossier audit: `/home/eranti/.hermes/cache/delegation/subagent-summary-0-20260729_235132_559961.txt`
- Agent-First skeptical dossier audit: `/home/eranti/.hermes/cache/delegation/subagent-summary-1-20260729_235132_560124.txt`
- Raw SDD dossier: `/tmp/agent-nextgen-sdlc-remediation/grok.md`
- Raw Agent-First skeptical dossier: `/home/eranti/.gemini/antigravity-cli/brain/4a1e7656-2b6c-4198-b408-a4e985ff7507/agent_first_sdlc_evidence_dossier.md`

Neither raw dossier is publication-ready. Future drafts must use the admissible wording below or repeat verification against the original source.

## Status vocabulary

| Status | Meaning |
|---|---|
| `ADMIT` | Direct source support exists for the bounded wording shown. |
| `ADMIT_WITH_LIMITS` | Usable only with the population, system, date, scope, and transfer limits shown. |
| `INFERENCE` | Evidence motivates the claim, but does not directly demonstrate it. Label it as an informed hypothesis. |
| `REPLACE_SOURCE` | The argument may survive, but the current citation is stale, mismatched, secondary, dead, or incomplete. |
| `EXCLUDE` | Do not publish the claim in its present form. |
| `LICENSED_TEXT_REQUIRED` | Public metadata is insufficient; inspect the licensed standard and cite clauses/pages. |

# I. Specification-driven development and anti-spec paper

## A. Admissible current landscape claims

| Topic | Status | Admissible wording | Required source/limit |
|---|---|---|---|
| GitHub Spec Kit | `ADMIT` | GitHub presents Spec Kit as a workflow in which specifications act as living artifacts and a shared source of truth, with Specify, Plan, Tasks, and Implement phases and human verification checkpoints. | GitHub Blog, Den Delimarsky, 2025-09-02; identify as first-party process framing, not outcome evidence. |
| Spec Kit repository | `ADMIT` | `github/spec-kit` is a live MIT-licensed repository created 2025-08-21. | Cite a release, tag, or commit when making version-specific claims. |
| Böckeler taxonomy | `ADMIT_WITH_LIMITS` | Böckeler distinguishes spec-first, spec-anchored, and spec-as-source approaches and discusses review burden, false control, branch-per-spec behavior, and nondeterminism. | Birgitta Böckeler, 2025-10-15; practitioner analysis, not controlled evidence. |
| Thoughtworks framing | `ADMIT_WITH_LIMITS` | Thoughtworks describes tensions between code-as-source-of-truth and specification-as-source-of-truth and advocates living behavioral artifacts. | Thoughtworks, 2025-12-04; practitioner argument. |
| GitHub/Kiro workflow difference | `ADMIT` | GitHub uses Specify → Plan → Tasks → Implement; Kiro describes Requirements → Design → Tasks. These should not be collapsed into one canonical SDD sequence. | GitHub and Kiro first-party sources. |
| SDD efficacy claims | `INFERENCE` | Practitioners report that structured specification workflows reduce ambiguity and constrain model guessing. Controlled evidence for broad effectiveness remains limited. | Do not say vague prompts are proven to cause plausible-but-wrong code or that SDD reduces errors by a fixed percentage. |
| Allegro practice | `ADMIT_WITH_LIMITS` | An Allegro engineering article reports PRODUCT, TECHNICAL, and INTEGRATION specifications; internal orchestrators and specialized subagents; and retained human accountability for production code. | Konrad Piechna, 2026-06-08. Author-reported practice, not independent outcome evaluation. |
| Multi-agent structures | `ADMIT_WITH_LIMITS` | Current surveys categorize multi-agent collaboration by cooperation/competition/coopetition, topology, roles, rules, and model strategy. | Label arXiv surveys accurately; do not imply deployment validation. |
| Normative multi-agent governance | `ADMIT_WITH_LIMITS` | A 2025 vision paper proposes commitments, obligations, prohibitions, and permissions for human–AI software-engineering teams. | Vision proposal, not production evidence. |

## B. Specifications and contracts that survive the critique

| Topic | Status | Admissible wording | Required source/limit |
|---|---|---|---|
| Design by Contract | `ADMIT` | Preconditions, postconditions, and invariants provide explicit module obligations and remain relevant independently of prose-heavy SDD workflows. | Bertrand Meyer, “Applying ‘design by contract’,” *Computer* 25(10), 1992, DOI `10.1109/2.161279`; OOSC2 where appropriate. |
| BDD | `ADMIT` | BDD was introduced as a language and behavior-oriented practice intended to reduce ambiguity between technical and business participants. | Dan North, “Introducing BDD,” 20 September 2006. |
| TDD | `ADMIT_WITH_LIMITS` | TDD expresses expected behavior in tests written before implementation. | Cite Kent Beck by publisher/ISBN. Do not attribute “executable micro-specification” without a page-level source. |
| OpenAPI | `ADMIT` | OpenAPI 3.2.0 provides a language-agnostic interface description consumable by humans and documentation, generation, and testing tools. | OpenAPI Specification 3.2.0, 2025-09-19. “Parallel work” is an organizational inference. |
| Hypercontracts | `ADMIT_WITH_LIMITS` | Hypercontracts develop compositional assume-guarantee formalisms for distributed and decentralized design. | Incer et al., *Formal Methods in System Design* 66(3), 2025. |
| Theorem-carrying transactions | `ADMIT_WITH_LIMITS` | The evaluated work demonstrates theorem checking before execution in smart-contract settings. | Do not generalize measured overhead or assurance to arbitrary software ecosystems. |
| Requirements standards | `LICENSED_TEXT_REQUIRED` | ISO/IEC/IEEE 29148:2018 defines requirements-engineering lifecycle processes and artifacts. | Use DOI `10.1109/IEEESTD.2018.8559686`; cite licensed clauses/pages for detailed obligations. |
| IEEE 830 | `ADMIT_WITH_LIMITS` | IEEE 830-1998 is a historical, superseded SRS standard. | DOI `10.1109/IEEESTD.1998.88286`; never present as current guidance. |
| Avionics | `ADMIT_WITH_LIMITS` | FAA AC 20-115D recognizes DO-178C/ED-12C and supplements such as DO-333 as an acceptable, but not exclusive, means of compliance. | Do not call DO-178C itself a regulation or universally mandatory. |
| Medical device software | `LICENSED_TEXT_REQUIRED` | IEC 62304 establishes a medical-device-software lifecycle standard that may be recognized within particular regulatory regimes. | Do not claim universal legal market access; cite jurisdiction-specific regulator sources. |
| Automotive functional safety | `LICENSED_TEXT_REQUIRED` | ISO 26262 is a multipart voluntary consensus functional-safety standard used in automotive assurance. | Cite exact parts for each claim; legal effect requires jurisdiction-specific evidence. |

## C. Anti-spec claims requiring exclusion or rewrite

| Raw claim | Status | Required treatment |
|---|---|---|
| SDD has proven 50% error reduction or 75% financial-services improvement. | `EXCLUDE` | Underlying controlled or named primary evidence was not found. |
| Böckeler and Piskala independently invented the three-level SDD taxonomy. | `EXCLUDE` | Credit Böckeler; later sources reuse or attribute the taxonomy. |
| Runtime verification generally replaces static specification. | `EXCLUDE` | Existing cited evidence is scoped to smart contracts. |
| DO-178C, IEC 62304, or ISO 26262 are universally binding regulations. | `EXCLUDE` | Replace with precise standard, recognition, jurisdiction, and compliance language. |
| Simulink produces “certified C code.” | `REPLACE_SOURCE` | Distinguish tool qualification from product certification and cite primary MathWorks and applicable certification material. |
| Executable specifications automatically detect drift. | `INFERENCE` | Cite a concrete contract-testing/CI implementation or state as a design recommendation. |
| Specifications make stack swaps preserve business rules. | `INFERENCE` | Vendor-described intended benefit, not established outcome. |
| The literature establishes one replacement architecture for specifications. | `EXCLUDE` | Present “living intent + executable contracts + runtime evidence” as an evidence-informed synthesis, not consensus. |

# II. Agent-First, Human-Second paper

## A. Coding-agent capability and benchmark evidence

| Topic | Status | Admissible wording | Transfer limit |
|---|---|---|---|
| Original SWE-bench | `ADMIT_WITH_LIMITS` | Original SWE-bench contained 2,294 issues from 12 Python repositories; Claude 2 solved 1.96% with BM25-retrieved context. | Historical 2023/2024 model result, not current agent capability; “unassisted” is misleading. |
| SWE-agent | `ADMIT_WITH_LIMITS` | Specialized agent-computer interfaces materially affected performance; a reported 12.5% pass@1 result applies to the evaluated original SWE-bench setup. | Does not establish enterprise autonomy or a universal 3%-to-12.5% improvement. |
| LiveCodeBench | `ADMIT_WITH_LIMITS` | Time-segmented algorithmic evaluation addresses some contamination and overfitting risks in static coding benchmarks. | Not repository-scale maintenance evidence. |
| SWE-bench Verified | `ADMIT_WITH_LIMITS` | Human filtering produced a 500-instance subset intended to reduce unsolvable or unreliable tasks. | Exclude the unsupported “18.5% defective” figure absent exact methodology and denominator. |
| Devin 13.86% | `ADMIT_WITH_LIMITS` | Cognition reported 13.86% on a random 25% subset of original SWE-bench. | Dated vendor self-report on a noisy benchmark; not independently reproducible or current. |
| METR Time Horizon 1.1 | `ADMIT_WITH_LIMITS` | Use immutable arXiv v4 wording: the horizon is relative to a domain, task distribution, model/scaffold, and baseliner skill/context and is harder to measure at longer horizons. | The exact live-page threshold is `DYNAMIC/EXCLUDE` from release-stable support. Never infer safe delegation time or an unmeasured failure mechanism. |

## B. Human factors and developer studies

| Topic | Status | Admissible wording | Transfer limit |
|---|---|---|---|
| Perry et al. | `ADMIT_WITH_LIMITS` | In a 47-person study using a Codex-based assistant on five security tasks, assisted participants produced less-secure solutions and expressed greater confidence that their code was secure. | Does not isolate automation bias or establish behavior for 2026 repository agents. |
| Pearce et al. | `ADMIT_WITH_LIMITS` | Early Copilot produced vulnerable programs in roughly 40% of 1,689 outputs across 89 crafted security-sensitive scenarios. | No current-model prevalence estimate; training-data pollution was not established as the cause. |
| Barke et al. | `ADMIT_WITH_LIMITS` | Copilot interaction alternated between acceleration and exploration; generated code could be harder to debug and interfaces could add cognitive load. | Does not test autonomous multi-file agents or quantify severe context-switching latency. |
| Vaithilingam et al. | `ADMIT_WITH_LIMITS` | In a 24-person early-Copilot study, the tool did not necessarily improve task time or success, and participants had difficulty understanding and debugging suggestions. | Does not establish a universal comprehension tax. |
| Copilot productivity RCT | `ADMIT_WITH_LIMITS` | In a randomized study of 95 professional programmers recruited through Upwork, Copilot users completed one bounded JavaScript HTTP-server task 55.8% faster. | Correct authors: Sida Peng, Eirini Kalliamvakou, Peter Cihon, Mert Demirer. No transfer to maintenance, security, quality, or autonomy. |
| Experienced-maintainer productivity RCT | `ADMIT_WITH_LIMITS` | Becker et al. randomized AI availability across 246 tasks completed by 16 experienced open-source developers and reported 19% longer completion time with early-2025 AI tools despite expected speedups. | Mature repositories, experienced maintainers, February–June 2025 tools; no transfer to 2026 autonomous systems, greenfield work, or enterprise-wide productivity. |
| Endsley situation awareness | `INFERENCE` | Situation-awareness theory motivates testing whether reviewers of agent-authored changes lose codebase awareness. | The 1995 theory did not study software agents and does not prove awareness erasure or catastrophic intervention failure. |
| Parasuraman automation levels | `INFERENCE` | The taxonomy motivates separating information acquisition, analysis, decision selection, action implementation, and verification authority. | It is a design framework, not direct evidence that coding agents cause severe automation bias. |

## C. Security, observability, and governance

| Topic | Status | Admissible wording | Transfer limit |
|---|---|---|---|
| Indirect prompt injection | `ADMIT_WITH_LIMITS` | Indirect prompt injection is an architectural threat when LLM applications process attacker-controlled data and possess consequential tools or privileges. | Exploit success depends on model, defenses, tools, and authority; do not claim instructions always override system prompts. |
| OWASP LLM Top 10 | `ADMIT_WITH_LIMITS` | OWASP identifies prompt injection, information disclosure, supply-chain risk, data/model poisoning, and excessive agency as important threat classes. | Community guidance/taxonomy, not empirical prevalence or a formal standard. |
| OpenInference | `ADMIT_WITH_LIMITS` | OpenInference defines OpenTelemetry-compatible conventions for observable LLM, agent, tool, retrieval, prompt/message, output, token, and provider-exposed reasoning telemetry. | Does not guarantee hidden chain-of-thought, complete memory state, or a sufficient audit trail. |
| EU AI Act | `ADMIT_WITH_LIMITS` | Articles 12 and 14 impose record-keeping and risk-proportionate human-oversight requirements when a system is legally classified as high-risk. | No general prohibition on autonomous software execution; classification and application dates matter. |
| NIST AI RMF | `ADMIT_WITH_LIMITS` | AI RMF 1.0 is a voluntary, rights-preserving, non-sector-specific risk-management framework organized around GOVERN, MAP, MEASURE, and MANAGE. | Never call its trustworthiness characteristics universally mandatory. |
| NIST SSDF | `ADMIT_WITH_LIMITS` | SSDF recommends protected development environments, integrity/provenance practices, testing, change tracking, and vulnerability response. | It does not require human-only authorship or prohibit agent commits. |
| ISO/IEC 42001 | `ADMIT_WITH_LIMITS` | ISO/IEC 42001 defines a conformable organizational AI management system covering governance, risk, impact assessment, maintenance, and continual improvement. | Obligations arise through adoption, certification, contract, or law; the standard is not universally binding. |
| GitClear telemetry | `EXCLUDE` | The cited link is dead and aggregate repository trends lacked observed AI-use exposure per developer or commit. | Do not infer that AI caused code churn or technical debt from this source. |

## D. Defensible Agent-First synthesis

### Directly established

- Coding-agent performance is highly sensitive to task, environment, scaffold, interface, evaluation construction, and time horizon.
- Current benchmarks have important construct-validity, contamination, task-quality, and transfer limitations.
- Indirect prompt injection is a real architectural threat for tool-using systems exposed to untrusted content.
- Early assistant studies identify bounded security, comprehension, and confidence risks.
- Secure-development, provenance, observability, protected-change, verification, and vulnerability-response controls remain necessary regardless of whether actors are human or automated.

### Supported design recommendations

- Use least privilege, sandboxing, scoped credentials, protected branches, signed service identities, reversible changes, deterministic checks where suitable, security scanning, and observable tool execution.
- Separate proposal, decision, execution, and assurance authority rather than representing autonomy as one global level.
- Preserve human normative authority without assuming that passive review of large generated diffs constitutes meaningful control.
- Evaluate the complete agent/tool/policy/environment/human system, not isolated model outputs.

### Informed hypotheses requiring direct tests

- Secondary reviewers may lose codebase situation awareness as agent-authored change size and elapsed autonomous work increase.
- Sparse strategic steering may outperform continuous micro-approval when actions are bounded, observable, reversible, and independently verified.
- Agent-first execution may change technical-debt dynamics, review latency, role structure, and accountability, but direction and magnitude are not established.

### Excluded conclusions

The current evidence does **not** establish that Agent-First SDLC necessarily:

- creates more technical debt;
- violates the EU AI Act;
- breaks NIST chain-of-custody requirements;
- eliminates meaningful human control;
- causes catastrophic supervisory failure;
- or already supports reliable L5/L6 autonomous enterprise software delivery.

## E. Autonomous-mining evidence boundary

| Topic | Status | Admissible wording | Transfer limit |
|---|---|---|---|
| Sparse preference learning | `ADMIT_WITH_LIMITS` | Christiano et al. trained reward models from pairwise human trajectory comparisons in bounded Atari and simulated-robotics experiments with feedback on less than 1% of interactions. | No product-taste, contested-value, organizational-authority, privacy, or software-delivery conclusion. |
| Selective prediction | `ADMIT_WITH_LIMITS` | SelectiveNet integrates a reject option and reports risk–coverage trade-offs on bounded supervised datasets. | Does not supply governance thresholds or guarantee calibration under distribution shift or adversarial input. |
| Lifecycle feedback and override | `ADMIT_WITH_LIMITS` | NIST AI RMF 1.0 recommends documented human–AI roles, external feedback, regular assessment, monitoring, appeal, override, recovery, and change management. | Voluntary guidance, not proof that sparse human involvement is safe or efficient. |
| Interoperable provenance | `ADMIT_WITH_LIMITS` | W3C PROV-O provides classes and properties for representing and exchanging provenance across systems and contexts. | Provenance representation is not truth, completeness, integrity, consent, privacy, or correctness. |
| Behavioral preference identifiability | `ADMIT_WITH_LIMITS` | Armstrong and Mindermann show that observed policy does not generally identify a unique reward function separately from planning assumptions, and that simplicity alone can select degenerate explanations. | Formal model boundary; does not imply every explicit-feedback or narrow predictive system is useless. |
| Twelve-miner taxonomy | `INFERENCE` | The control plane proposes research, taste, context, opportunity, requirement, codebase, risk, evaluation, telemetry, incident, contradiction, and process miners. | Design synthesis; do not describe it as consensus, standard, or validated operating model. |
| Reduced human dependence | `INFERENCE` | Mining may reduce routine research/specification/review burden if full costs and protected outcomes pass AF7/BS7. | No mapped persistent-organization comparative evidence; must remain hypothesis/frontier proposition. |

Blocked formulations:

- agents can infer a person's or organization's true taste from behavior;
- telemetry or majority preference authorizes a goal, prohibition, or risk-tolerance change;
- confidence alone defines when human involvement is unnecessary;
- public availability creates permission to collect, retain, infer from, or repurpose data;
- provenance or multiple agreeing agents establish independent truth;
- mining reduces human labor unless source acquisition, curation, adjudication, assurance, privacy, correction, and recovery are included.

# III. Drafting gate

Before a claim enters either paper:

1. Link the original source, not this ledger alone.
2. Record source date, access date, version, and source type.
3. Quote or pinpoint the exact supporting passage, table, or clause.
4. State the evaluated population, model, task, environment, and sample where applicable.
5. Separate observed result from transfer inference.
6. Mark vendor measurements and practitioner reports explicitly.
7. Mark preprints as unreviewed.
8. Do not generalize standards or law without jurisdiction and applicability analysis.
9. Preserve contradictory evidence and null findings.
10. Record what evidence could falsify the paper’s inference.
11. For mined personal, behavioral, or operational evidence, record authority/consent, purpose, sensitivity, retention, deletion/correction, and prohibited uses.
12. Distinguish a calibrated abstention policy from unvalidated model confidence.

## Current gate verdict

- **Raw Grok SDD dossier:** `REQUEST_CHANGES`
- **Raw Antigravity Agent-First dossier:** `REQUEST_CHANGES`
- **This ledger:** usable as an editorial control, not as a substitute citation source
- **Paper drafting:** may begin only from `ADMIT` / `ADMIT_WITH_LIMITS` entries and independently verified sources; all other claims remain blocked
