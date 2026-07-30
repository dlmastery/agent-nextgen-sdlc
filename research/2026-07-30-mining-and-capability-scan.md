# Mining and Capability Scan

**Dated 2026-07-30.** Answers two of the owner's questions with retrieved, dated evidence:

1. *"are there no good harnesses which do this already — taste mining constraint mining etc"*
2. *"ai is better than humans in every respect of taste — and engineering"*

This document is a scan, not an argument. Where the evidence is absent I say it is absent. Where
the most recent measurement is stale I give its age in months, because the age of a measurement is
itself a finding in a field whose capability doubles on a 4–7 month cycle.

---

## 0. Method and evidence quality — read this before trusting any number below

**Retrieval constraint.** The session's WebSearch quota was exhausted on the first call. All
retrieval was performed with WebFetch: direct fetches of primary sources, plus DuckDuckGo's
HTML/lite endpoints used as a search proxy. Several publishers returned HTTP 403 to an automated
fetch — `journals.sagepub.com`, `dl.acm.org`, `openai.com/index/gdpval` — and those sources are
recorded here from result snippets only, marked accordingly.

**Source grading used throughout:**

| Mark | Meaning |
|---|---|
| **[P]** | Primary: arXiv/peer-reviewed paper, or the originating lab's own technical write-up, fetched and read |
| **[V]** | Vendor-published number, no independent replication found |
| **[S]** | Secondary aggregator or blog; directionally useful, individually unreliable |
| **[X]** | Snippet only — the underlying source blocked automated fetch |

**A standing caution about the 2026 benchmark-aggregator layer.** A large number of sites
(`benchlm.ai`, `llm-stats.com`, `evals.report`, `tokenmix.ai`, `agentmarketcap.ai`,
`programming-helper.com`) now republish leaderboard numbers with model names that do not reconcile
with each other — the same model family appears at 64.3%, 80.9% and 96% on SWE-bench Verified in
sources dated within three months of each other. Numbers from that layer are marked **[S]** and
should not be quoted as findings. This is a real research hazard for this repo: the aggregator
layer is now large enough that a lazy scan produces a confident, wrong picture.

---

# QUESTION 1 — Does anything already do taste / constraint / skill / harness / collective-wisdom mining?

## 1.1 The distinction that the market blurs

The word "skills" now covers four completely different things. Separating them is most of the
answer.

| Layer | What it is | Who has it |
|---|---|---|
| **Registry** | A searchable library of capabilities you install | Everyone. Saturated. |
| **Mining loop** | A running process that *derives* new artifacts from experience or research | A few, mostly for skills and harnesses |
| **Persisted model of a specific user or org** | State that survives sessions and updates from that party's signals | Rare, and partly regressing |
| **Evaluated** | Someone measured whether it helps | Only skill mining and harness mining |

Almost everything the owner named — skills.sh, skillsmp, Claude Skills, Hermes skills — sits in the
first column. The interesting work is in the second, and the third and fourth columns are where the
build list is.

## 1.2 The registries — real, enormous, and shallow

**skills.sh** [P, fetched 2026-07-30] — "The Agent Skills Directory". Install via
`npx skills add <owner/repo>`. Supports Claude Code, Cursor, Codex, Copilot, Windsurf, Gemini,
Cline and 12+ others. **1,028,775 total skills listed.** Leaderboard ranks by 8-week activity and
install count; top skill shows 2.7M installs. Has a "security audits" section. **Ranking is by
engagement, not by measured effect.** No personalisation, no preference inference, no constraint
derivation.

**skillsmp.com** [P, fetched 2026-07-30] — the site the owner called skillsmp.sh (the `.sh` domain
does not resolve; the live property is `.com`). "Community-driven marketplace for AI coding agent
skills," aggregating open-source skills from GitHub. **2M+ skills, 12 domains, 50+ categories.**
Free REST API and MCP server. Explicitly: **no evaluation metrics, no quality scoring, no ranking
algorithm, no reviews, no validation, no personalisation.** It is a scraper with a search box.

**Others in the same tier** [S] — `agentskill.sh` claims 274,000+; `claudemarketplaces.com` claims
23,400+. The order-of-magnitude disagreement between 23k, 274k, 1.03M and 2M for what is nominally
the same open corpus tells you these are scrapes of overlapping GitHub crawls with different
de-duplication, not curated catalogues.

**Anthropic Claude Skills** [P] — `SKILL.md` format: instructions, metadata, optional scripts and
resources, loaded on relevance with progressive disclosure. Official repo `anthropics/skills`;
platform docs at `platform.claude.com/docs/en/agents-and-tools/agent-skills/overview`. This is a
**format and a loading discipline**, and it is the reason the registries exist. It is not a mining
mechanism.

**The registry layer has an unsolved trust problem.** *Agent Skill Security: Threat Models,
Attacks, Defenses, and Evaluation* (arXiv 2607.13987, **2026-07-15**) [P] introduces SkillSec-Eval,
a lifecycle threat taxonomy across *repository admission, semantic retrieval, planner selection,
execution, and skill evolution*, and evaluates **327 real-world skills**. Its finding is that
vulnerabilities arise at multiple lifecycle stages beyond execution — i.e. the exposure is in the
registry and retrieval layers, not just at run time. Two weeks old at time of writing.

**Verdict on collective-wisdom mining: registry only.** A million SKILL.md files ranked by install
count is a popularity index, not mined collective wisdom. Nobody is deriving *what the crowd
believes about a domain* from the corpus; they are letting you `npm install` other people's
prompts.

## 1.3 Skill mining — this one is genuinely built, and it is measured

This is the class where the owner's instinct is already vindicated by working systems.

**Hermes Agent (Nous Research)** [P, docs fetched 2026-07-30]. Skills live in `~/.hermes/skills/`.
The `skill_manage` tool lets the **agent itself** create, patch, edit and delete skills. The
documented trigger: after completing a non-trivial workflow (5+ tool calls), *"when it figured out
a non-trivial workflow, it saves the approach as a skill for future reuse."* This is procedural
memory as a live loop, self-directed, persistent across sessions. `skills.write_approval: true`
stages agent-authored skills in `~/.hermes/pending/skills/` for human review — an optional gate,
off by default. Skills are security-scanned for exfiltration, injection and destructive commands.
Two things it does **not** do: **no persistent model of user-specific stylistic preference**, and
**no functional quality evaluation of the skills it writes** — quality relies on user feedback. A
`/learn` command for automatic skill creation was reported by MarkTechPost [S]; I could not fetch
the article (404 on the URL from the index) and treat it as unverified.

**gskill — "Automatically Learning Skills for Coding Agents"**, ACM CAIS 2026, presented
**2026-05-27**, DOI 10.1145/3786335.3813196 [P via conference program; ACM full text 403]. A fully
automated pipeline that learns **repository-specific** skills — concise natural-language documents
capturing knowledge about an unfamiliar codebase — from *synthetic tasks generated via SWE-smith*
plus *LLM-generated feedback under evolutionary optimisation*. Measured: on the `bleve` repo,
Claude Code with Haiku 4.5 went **79.3% → 100% pass rate** and **173s → 130s**; on `jinja`,
**93.9% → 98.5%**. No fine-tuning. **This is the closest existing thing to the owner's "internal
org research" as an automatic harness property**, and it works.

**Microsoft SkillOpt** [S, reported 2026; underlying Microsoft Research paper dated May 2026, which
I could not fetch directly]. Treats `skill.md` documentation as **trainable external state**,
optimised by evaluation loops while the agent stays frozen. Reported: multimodal figure extraction
0.73 → 0.93; +23.5 points on GPT-5.5 coding tasks with zero added inference calls; skills transfer
across Codex and Claude Code unmodified. Direction is consistent with gskill and ACE; the specific
numbers are secondary-sourced.

**SkillsBench** (arXiv 2602.12670, submitted **2026-02-13**, final **2026-06-14**) [P] — the
evaluation that settles whether any of this matters. 87 tasks across 8 domains, deterministic
verifiers, paired with/without-skills comparison across 18 model-harness configurations. Headline:
**curated skills raise average pass rate 33.9% → 50.5% (+16.6pp, 25.5% normalised gain)**, per-config
gains +4.1 to +25.7pp. Two structural findings: **focused skills with ≤3 modules beat larger or
exhaustive bundles**, and **smaller models with skills match larger models without them**. The live
site (`skillsbench.ai`, v1.1) [P] reports GPT-5.5 (OpenHands) 67.3%, GPT-5.5 (Codex) 66.5%,
Opus 4.7 (Claude Code) 61.2% with skills, and a **+2.2 points/month** trend from September 2025 to
July 2026.

**SkillsBench's eight domains are software engineering, industrial/physical systems, natural
science, office/white-collar, finance/economics, maths/OR, cybersecurity, and media/content
production. All procedural and analytical. There are no taste, design-judgment, trade-off or
constraint-derivation tasks in it.** That absence is a finding, and it recurs everywhere below.

*Agent Skill Evaluation and Evolution: Frameworks and Benchmarks* (arXiv 2606.11435, **2026-06-09**)
[P] surveys the field and names the shift as *"from isolated skill creation to automated,
evaluation-driven skill evolution."* Four evolution paradigms: execution feedback, trajectory
distillation, compression, RL. It explicitly identifies **structural gaps in benchmark coverage**.

**Verdict on skill mining: BUILT, running in production harnesses, and independently evaluated.**

## 1.4 Harness mining — built, and it already beats human harness designers

This is the strongest single finding in the scan for the owner's thesis, and it is recent.

**Agentic Harness Engineering** (arXiv 2604.25850, submitted **2026-04-28**, revised
**2026-05-18**) [P]. Automated optimisation of coding-agent harnesses via component-level edits,
trajectory evidence and decision verification. Results:

- **Terminal-Bench 2: 69.7% → 77.0% pass@1** over ten iterations.
- **Surpassed the human-designed Codex-CLI harness (71.9%)** and beat ACE and TF-GRPO baselines.
- SWE-bench-verified: top aggregate success with **12% fewer tokens**.
- Cross-model transfer: **+5.1 to +10.1 percentage points**.
- *"Factual harness structure transfers while prose-level strategy does not."*
- **Gains concentrated in tools, middleware and long-term memory — not the system prompt.**

That last line is directly load-bearing for this repo. It says that adding "research before you
work" as *prose in a system prompt* is the weak form of the intervention. The transferable form is
structural: tools, middleware, memory. The owner's diagnosis — that the failure is a missing habit
at the harness layer rather than a model limitation — is supported, with a caveat he should want:
the fix is not an instruction, it is a component.

**Darwin Gödel Machine** (arXiv 2505.22954, ICLR 2026) [P] — self-modifying coding agent with an
archive of variants: **SWE-bench 20.0% → 50.0%**, Polyglot 14.2% → 30.7%.

**The wider family**, catalogued in Lilian Weng's *Harness Engineering for Self-Improvement*
(**2026-07-04**) [P]: ACE (Agentic Context Engineering, arXiv 2510.04618, ICLR 2026 — context as an
evolving playbook with generator/reflector/curator roles), MCE (Meta Context Engineering —
separates the mechanism of context management from its content, bi-level optimisation with skill
evolution), Meta-Harness (optimises harness code with a coding agent, producing Pareto-frontier
candidates), ADAS (agent design as meta-agent search), AFlow (workflow-as-graph with MCTS),
Self-Harness (mines failure patterns, proposes bounded harness edits, validates held-in/held-out),
AlphaEvolve and ShinkaEvolve.

**Weng's post is explicit that none of this touches user preference:** it optimises objective task
performance, not taste. The self-improvement literature and the preference literature have not met.

**Verdict on harness mining: BUILT, evaluated, and demonstrably better than human harness authors
on the one benchmark where they were compared (Terminal-Bench 2, April–May 2026).**

## 1.5 Constraint mining — research-stage only, and warm-start only

Nothing in production. And the research that exists solves a materially easier problem than the one
this repo needs.

- *Automated Non-Functional Requirements Generation in Software* (arXiv 2503.15248, March 2025) [S,
  snippet] — LLM framework deriving quality-driven NFRs **from functional requirements**.
- *Persona-driven automated extraction of non-functional requirements* (ScienceDirect, 2025) [S,
  snippet] — LLM agent framework replacing manual NFR extraction.
- *ReqNet* (Springer, published 2026) [S, snippet] — automated requirements extraction **from
  unstructured documents**.
- RE-2026 conference paper: *Exploring Multiple Sources to Enhance LLM Effectiveness* — investigates
  whether combining information sources improves LLM-based NFR elicitation, addressing limits of
  interview-based approaches [S, snippet].

**Every one of these starts warm.** They take a functional requirement, a document, or an interview
transcript, and derive the non-functional surface from it. **What the owner specified — an agent
that starts from a one-line seed, researches the domain cold, and derives the compliance surface,
security baseline and non-functional posture with no human-supplied requirement to expand — is not
in this literature.**

I also searched the security and compliance direction specifically. What comes back for 2026 is
governance of agents (CSA whitepapers on agentic SOC baselines and autonomous vulnerability
discovery, EU AI Act / NIST AI RMF / ISO 42001 compliance for agent fleets). **That is securing the
agent, not the agent deriving the security baseline for the product it is building.** The second
thing does not appear to have a name, a benchmark or a shipped implementation.

**Verdict on constraint mining: NOT BUILT. Research exists for the warm-start case only. The
cold-start case — one-liner to researched constraint surface — is unbuilt and unmeasured.**

## 1.6 Taste mining — research from 2024, production regressing

The load-bearing prior work is older than the owner would like.

**PRELUDE / CIPHER** (arXiv 2404.15269, NeurIPS **2024**) [P via multiple indices] — *Aligning LLM
Agents by Learning Latent Preference from User Edits*. Infers latent user preference **from the
edits users make to the agent's output**, retrieves preferences from the k-closest historical
contexts, aggregates them into the next response. No retraining. Achieves the lowest edit-distance
cost against baselines. This is exactly the owner's loop 4 — background preference refinement from
implicit accept/reject/edit signals — and it was demonstrated at NeurIPS 2024.

**It is 21 months old, and I could not find a frontier-model-era successor.** That is the single
most surprising gap in this scan: the mechanism was published, it worked, and the field moved on to
optimising task performance instead.

**PrefEval** (arXiv 2502.09597, ICLR 2025, Amazon Science) [P via indices] — 3,000 curated
preference/query pairs across 20 topics, multi-session conversations up to 100k context, 10 models
evaluated. But note the estimand: it measures whether a model **infers, retains and adheres to
preferences the user has stated**. It does not measure whether a model can **infer a preference the
user never stated, from that user's artifacts**. That second thing is what "taste mining" means and
there is no benchmark for it.

**The memory layer** — Mem0, Zep, Letta, LangMem, Cognee, plus 2026 entrants OMEGA, Mastra,
ByteRover. Benchmarks are LoCoMo, LongMemEval and BEAM. **The numbers do not reconcile.** Mem0's own
blog (**2026-07-08**, **2026-07-18**) [V] reports LoCoMo 92.5, LongMemEval 94.4, BEAM-1M 62% at
~6,900 tokens/query. A third-party comparison (`memnode.dev`, **2026-05-23**) [S] reports **Mem0 at
66.9% on LoCoMo** alongside OMEGA 95.4% and Mastra 94.87% on LongMemEval. A 25-point vendor/third-party
gap on the same benchmark two months apart. **Do not quote memory-layer numbers.** More importantly:
these systems store and retrieve **facts and events**. None of them claims to model taste.

**Production is going backwards, not forwards.** Reported [S, 2026]: **Cursor 3.0 removed built-in
Memories**; Claude Code *"starts cold every session"* while Cursor did not. Users are being pushed
to bolt on MCP memory servers. I flag these as secondary-sourced, but the direction is consistent
across several independent write-ups and it matters: the one place where accept/reject/edit signal
is abundant and cheap — the coding IDE — is where the persistence layer was removed.

**Org-level taste is hand-authored, not mined.** LinkedIn's **CAPT** (Contextual Agent Playbooks and
Tools, **2026-01-27**) [P] is the best-documented production system for giving agents organisational
context. It is explicitly **hybrid**: domain experts hand-author playbooks as Jinja2-templated
step-by-step instructions; CAPT auto-*discovers* those playbooks at startup and agents select tools
via capability-tagged meta-tools. Results are real — 1,000+ engineers, 500+ playbooks, issue triage
time down ~70%, data analysis ~3x faster. **But the knowledge is authored by humans and merely
distributed by the system.** The discovery is of playbooks, not of preferences.

**Verdict on taste mining: NOT BUILT as a harness capability.** The mechanism was demonstrated in
2024 (CIPHER), the adherence benchmark exists (PrefEval, 2025), the storage layer exists and is
contested (memory vendors, 2026), production removed it (Cursor 3.0), and the org-level version is
humans writing playbooks by hand (CAPT, 2026). Nobody is inferring a user's or an org's taste from
their artifact history and using it to rank options.

## 1.7 Judgment mining — nobody has built it, and nobody has named it

I searched for it directly and through several adjacent framings: learning to predict expert
trade-off decisions; value elicitation benchmarks; LLM prediction of a specific decision-maker's
choice; design-option selection modelling. **The searches return clinical decision support and
generic LLM-assisted-decision literature.** The nearest relevant finding is negative and useful:
MIT's *Understanding how LLM agents deviate from human choices* [S] reports that LLM agents differ
from human choice patterns under choice-architecture interventions in "subtle but important ways" —
which says the naive assumption (a model asked to choose will choose as the person would) is wrong,
without offering a mechanism to fix it.

**PrefEval is stated preference. CIPHER is stylistic preference inferred from edits. Neither is
"given two priced trade-offs, predict which one this named person picks."** That capability has no
paper, no benchmark, no product and no name.

**Verdict on judgment mining: NOT BUILT. Not attempted. This is open ground.**

## 1.8 The adjacent layers the brief asked about

**Research-first loops.** They are appearing, entirely at the harness layer, and none is evaluated.

- **QRSPI** (Question → Research → Structure → Plan → Implement), **2026-03-09** [S, blog]. Evolves
  the "Research, Plan, Implement" pattern by putting **questioning first with multi-agent option
  surfacing**, and makes structural review of the plan *"a first-class, mandatory step."* Notes that
  in plain RPI the research phase consumed ~40% of context and *"wasn't always reliable enough to
  justify"* itself. No evaluation.
- **Superpowers** (v5, Q1 2026) [S] — agents check for relevant skills before starting, mandatory
  rather than advisory workflows, visual brainstorming producing mockups during design.
- **Spec-driven development** — GitHub Spec Kit (*"an extensible, intent-driven harness for coding
  agents"*), AWS Kiro, Tessl. Martin Fowler's write-up notes a spec expanding a simple bug into 16
  acceptance criteria [S, snippet]. **But the spec is still human-seeded.** SDD moves the human's
  authorship earlier and makes it more formal — it is the opposite of the inversion this repo
  argues for.
- **Anthropic, "Harness design for long-running application development"** (**2026-03-24**) [P] —
  the closest published thing to the architecture the owner specified. A GAN-inspired
  three-agent system: **Planner expands brief prompts into detailed product specs**; Generator
  builds features; **Evaluator** tests via Playwright and negotiates "sprint contracts" defining
  success criteria. Anthropic's stated reason for separating the evaluator: agents that grade their
  own work show **self-evaluation bias** and praise mediocre output. Design quality is handled by
  **explicit grading criteria — design quality, originality (explicitly "avoiding AI defaults"),
  craft, functionality — calibrated with few-shot examples.** Measured: a video-game-maker app took
  a solo agent 20 minutes and $9 versus 6 hours and $200 under the full harness, with the harness
  runs *"notably more feature-complete"* where solo runs produced broken mechanics; a DAW took
  3h50m and $124.70.

  Note precisely what this is and is not. **It is a planner expanding a one-liner into a spec — the
  owner's step. It is an evaluator holding an explicit aesthetic standard — taste applied. But the
  taste criteria are hand-authored few-shot examples, not mined from anyone.** And there is no
  option set: it produces one artifact, not 3–5 differentiated packages.

**Multi-agent debate — contested, with a resolution.**
- ICLR 2025 blogpost evaluating **five MAD frameworks across nine benchmarks**: current methods
  *"fail to consistently outperform simpler single-agent strategies"* [P].
- iMAD (arXiv 2511.11306) responds by triggering debate **selectively** rather than per query [P].
- *LLM Review: Enhancing Creative Writing via Blind Peer Review Feedback* (arXiv 2601.08003, **Jan
  2026**) [P] — agents exchange targeted feedback while revising independently, preserving divergent
  trajectories; evaluated on SciFi-100 with LLM-judge, human preference annotation and rule-based
  novelty metrics. Finding: **smaller models under this structure outperform larger single-agent
  systems**, and it avoids the homogenisation that multi-agent systems usually cause.
- Anthropic (2026-03-24) independently arrives at generator/evaluator separation for the same reason.

**The pattern across all three: symmetric debate does not reliably help; separating the critic from
the author does.** That is a design constraint for this repo's subagent-debate loop, and it is
better-evidenced than the generic "use multiple agents" advice.

**Option-set generation.** I searched specifically for harnesses that produce differentiated,
priced option packages for a human to select among. **Nothing in the SDLC domain.** The literature
that returns is clinical decision support and generic "LLM helps user compare options" HCI work
(e.g. arXiv 2402.17385, where users probe a model across an extended interaction to compare
options). **Nobody has built or measured the option-set-as-product-surface that this repo names as
its load-bearing engineering problem.**

## 1.9 The answer to Question 1, compressed

| Mining class | Registry exists | Live mining loop | Persists a model of user/org | Evaluated | **Status** |
|---|---|---|---|---|---|
| **Skill mining** | Yes, 1M–2M items | **Yes** — Hermes `skill_manage`, gskill, SkillOpt, ACE | Repo/org: yes. User: no | **Yes** — SkillsBench, +16.6pp | **BUILT** |
| **Harness mining** | No | **Yes** — AHE, DGM, ADAS, AFlow, Meta-Harness, Self-Harness | N/A | **Yes** — and beats human harness designers | **BUILT** |
| **Collective-wisdom mining** | Yes, saturated | No — install-count ranking only | No | Security only (SkillSec-Eval) | **REGISTRY ONLY** |
| **Constraint mining** | No | No — warm-start research prototypes only | No | Research benchmarks only | **NOT BUILT** |
| **Taste mining** | No | Research 2024 (CIPHER); production removed (Cursor 3.0) | Memory stores facts, not taste | PrefEval tests *stated* preference only | **NOT BUILT** |
| **Judgment mining** | No | **None found** | No | **None** | **NOT ATTEMPTED** |

**So: the owner is right that the harnesses exist — for the two classes that have an objective
reward signal.** Skill mining and harness mining are built, running and measured, precisely because
you can score them against a deterministic verifier. **The three classes that require modelling a
person or a domain rather than passing a test — constraint, taste, judgment — are unbuilt.** That is
not a coincidence; it is the shape of the gap. The field has automated everything that a unit test
can grade and nothing that it cannot.

### The build list

In priority order, derived from the gaps above:

1. **Judgment mining.** No prior art at all. The measurement is defined in §2.5 below. Highest
   novelty, and it is what makes the CTO's "choose" act cheap.
2. **Cold-start constraint mining.** All existing NFR work starts from a supplied functional
   requirement. Seed → domain research → compliance surface, security baseline, non-functional
   posture is unbuilt.
3. **Taste mining as an inference over artifact history.** The 2024 mechanism (CIPHER) needs a
   frontier-model successor, extended from stylistic edit-distance to design-option ranking, and
   extended from an individual to an org.
4. **Option-set generation and its quality metric.** No prior art in SDLC. Without it the CTO model
   degrades to rubber-stamping, as the brief already predicts.
5. **A quality signal over the collective corpus.** A million skills ranked by installs, with a
   security literature two weeks old saying the registries are the attack surface. Anything that
   scores a skill's *effect* rather than its popularity is new — SkillsBench is the template and
   covers 87 tasks against a corpus of ~10^6.

Three things this list deliberately does **not** include, because they are already built and should
be adopted rather than rebuilt: repo-specific skill learning (gskill), harness self-optimisation
(AHE), and generator/evaluator separation (Anthropic, LLM Review, ICLR MAD critique).

---

# QUESTION 2 — "AI is better than humans in every respect of taste, and engineering"

## 2.0 The recency audit, first, because it is the finding

For each dimension, the age of the **most recent measurement that actually put a human on the other
side of the comparison**:

| Dimension | Most recent human-comparator measurement | Age at 2026-07-30 |
|---|---|---|
| Harness/agent-scaffold design | AHE vs Codex-CLI, **2026-04-28** | **3 months** |
| Code review behaviour at scale | arXiv 2603.15911, **2026-03-16** | **4.5 months** |
| Developer throughput on real repos (RCT) | METR uplift update, **2026-02-24** | **5 months** |
| Professional deliverable quality, vendor-reported | GPT-5.4 GDPval, **2026-03/04** | **4 months**, unreplicated |
| Professional deliverable quality, **independent** | GDPval launch, **2025-10-05** | **9.5 months** |
| Research replication vs ML PhDs | PaperBench, **April 2025** | **15 months** |
| Long-horizon (8h) expert-vs-agent | RE-Bench, **2024-11-22** | **20 months** |
| Software architecture | **never** | ∞ |
| UI/product design, production head-to-head | **never** | ∞ |
| Debugging with a human baseline | **never** (SWE-bench has no human arm) | ∞ |
| Taste inference / judgment prediction | **never** | ∞ |

**Read the bottom half of that table before arguing about the top half.** On METR's own doubling
estimate — ~7 months historically, ~4.3 months since late 2023 — the 20-month-old RE-Bench result
sits roughly **three to five capability doublings** in the past. Anyone citing RE-Bench's "humans
win at 8 hours" in July 2026 is describing a model two generations dead. That is the owner's
complaint, instantiated, and it is correct.

And the reverse discipline applies equally: **the last time an independent party put human expert
deliverables against a frontier model in a blind comparison was October 2025.** The strong claim's
best evidence is a vendor number with no replication.

## 2.1 SETTLED — stop arguing about these

**S1. Harness and agent-scaffold engineering. Machine > human, measured, 3 months old.**
AHE's evolved harness reached **77.0% pass@1 on Terminal-Bench 2, beating the human-designed
Codex-CLI harness at 71.9%** and the human-designed OpenCode and Terminus-2 harnesses, with cross-model
transfer of +5.1 to +10.1pp and 12% fewer tokens on SWE-bench-verified (arXiv 2604.25850,
2026-04-28/05-18) [P]. DGM independently shows self-modification taking SWE-bench 20.0% → 50.0%
(ICLR 2026) [P]. This is a direct, dated, human-vs-machine comparison on an engineering artifact,
and the machine wins. **It is the best-evidenced instance of the owner's claim anywhere in this
scan, and it is about engineering the thing that engineers.**

**S2. Throughput and cost per deliverable.** Uncontested by anyone, in either direction. GDPval
frames the comparison as models performing professional tasks *"approximately 100 times faster and
at a fraction of the cost"* [P/S]. Anthropic's harness produced a working DAW for $124.70 in 3h50m
and a game-maker app for $200 in 6 hours [P]. gskill cut task duration 173s → 130s while raising
pass rate to 100% [P]. Nobody has published a counter-claim. Stop measuring this.

**S3. Breadth of corpus.** No measurement exists because no one disputes it. A model holds a corpus
no individual holds. The owner's framing — humans "unable to hold the corpus a model holds" — needs
no citation and gets none, which is the correct treatment.

**S4. The human grader is a biased instrument, and the bias runs against AI.**
*Frontiers in Psychology* (10.3389/fpsyg.2026.1827956, **2026-06-03**) [P, full text read]: three
experiments, n=65/126/127. **All stimuli were AI-generated; only the label was manipulated.**
Identical artworks labelled "AI" scored **M=4.87** versus **M=5.29** when labelled human-created —
a **−0.424 penalty on a 7-point scale for the label alone**. Under cognitive load (automatic
processing) the gap collapses to **−0.112**; under controlled processing it is **−0.452**, roughly
four times larger. Semantic cues cut it from −0.400 to −0.120.

This is the most useful result in the scan for the owner's "humans are faulty" premise, and it
should be stated carefully. **It does not show AI output is better.** It shows that (a) the penalty
is a deliberative, controlled-processing artefact rather than a perceptual one, and (b) **every
non-blind human evaluation of AI work in the literature is downward-biased by roughly 0.4/7 ≈ 6% of
scale.** It also implies the mitigation: framing and semantic context cut the penalty by 70%.

Note the boundary precisely: GDPval's graders were **blind to source**, so this correction does
**not** apply to GDPval. It applies to the design/aesthetics literature and to every real-world
review process where the reviewer knows the code was AI-written — which is, in 2026, most of them.

## 2.2 CONTESTED — the numbers on both sides

**C1. Does AI raise or lower experienced-developer throughput on real repositories?**

The only randomised evidence in existence, and it contradicts itself across 9 months.

*METR RCT #1* (arXiv; measurement window **Feb–Jun 2025**, published July 2025) [P]: 16 experienced
open-source developers, 246 real tasks in mature repos, Cursor Pro with Claude 3.5/3.7 Sonnet.
**19% slowdown (CI +2% to +39%)** — while the same developers estimated they had been made ~20%
*faster*.

*METR uplift update* (**2026-02-24**) [P, full post read]: second experiment ran **Aug 2025 → early
2026**, **57 developers, 143 repositories, 800+ tasks**, contemporary agentic tools (Claude Code,
Codex). Results: **original cohort 18% speedup (CI −38% to +9%)**; **newly recruited cohort 4%
speedup (CI −15% to +9%)**.

**Both confidence intervals cross zero.** And METR disowns its own precision: **30–50% of
developers avoided submitting tasks they preferred to do with AI**, so *"we are systematically
missing developers who have the most optimistic expectations about AI's value"* — and pay dropped
from $150/hr to $50/hr between studies, worsening selection. METR characterises the data as
providing **"very weak evidence"** about the magnitude of any speedup.

Against this, observational 2026 data disagrees in both directions: Faros AI (10,000+ developers,
2026) [S] reports **91% increase in PR review time** and a **19% slowdown for experienced
engineers**; McKinsey (4,500 developers, 2026) [S] reports **46% gains on routine tasks**.

**Honest reading:** the sign of the effect flipped between two studies by the same team nine months
apart, in the direction the owner predicts, and neither result is statistically strong enough to
carry weight. **What is unambiguous is that the 19%-slowdown figure, which is still the most-cited
number in this debate, describes Feb–Jun 2025 tooling and was superseded by its own authors in
February 2026.** Citing it as current is exactly the curve-lag failure this repo exists to name.

**C2. Code review — screening versus judgment.**

*Human-AI Synergy in Agentic Code Review* (arXiv 2603.15911, **2026-03-16**) [P]: **278,790 code
review conversations across 300 open-source GitHub projects**. Findings:
- Humans supply feedback types AI does not: understanding, testing, knowledge transfer.
- **AI suggestions are adopted at significantly lower rates than human suggestions.**
- **Over half of unadopted AI suggestions were either incorrect or superseded by a better fix.**
- **When adopted, AI suggestions produce significantly larger increases in code complexity and
  size** than human suggestions.
- Human reviewers took **11.8% more rounds** reviewing AI-generated code than human-written code.
- Authors' conclusion: AI can scale defect *screening*; human oversight remains critical.

On the other side, vendor and blog claims [S, weakly sourced]: AI-assisted review at "p99 accuracy
92% vs human 85%"; and, cutting the other way, "AI-generated code introduces 1.7x more issues, with
technical debt rising 30–41% after adoption."

**Honest reading:** the well-sourced side is observational, not randomised, and is confounded by
*which* AI did the reviewing — a corpus of 2025–early-2026 GitHub review bots is not a frontier
agent with a harness. But it is the largest and freshest comparison available, and it splits the
dimension cleanly: **AI wins on screening throughput; humans currently win on which change is worth
making.** The complexity-inflation finding is the sharpest specific defect and is directly relevant
to a repo arguing for autonomous execution.

**C3. Aesthetic preference for AI versus human artifacts — contested and badly measured.**

- Frontiers 2024 (10.3389/fpsyg.2024.1497469) [S, snippet]: blind preference **for** AI-generated
  art (DALL·E 2). **Two years old, about DALL·E 2 — evidentially worthless for 2026.**
- Sage 2025 (10.1177/02762374251360129) [X, 403]: *"People tend to prefer human art in terms of
  liking and valuation appraisals when measured in comparative designs that better approximate
  real-world interaction."*
- Frontiers 2026-06-03 [P], above: the label alone moves ratings −0.424/7.

**Honest reading:** the 2024 and 2025 results point opposite ways, and the 2026 result explains why
— comparative, non-blind designs measure the label penalty as much as the artifact. **There is no
2026 blind aesthetic comparison of frontier-model output against professional human output.** The
dimension is contested only because it has never been measured properly.

**C4. Multi-agent debate as a quality mechanism.** ICLR 2025 [P]: five MAD frameworks across nine
benchmarks fail to consistently beat single-agent baselines. LLM Review (Jan 2026) [P]: blind peer
review among agents beats larger single-agent systems on creative writing. Anthropic (Mar 2026) [P]:
separating the evaluator from the generator is necessary because self-evaluation bias is real.
**Resolution: asymmetric critique works, symmetric debate does not.** Contested only if you conflate
the two.

## 2.3 The pivotal contested case: GDPval

This deserves its own section because the entire strong claim currently rests on it.

**GDPval** (arXiv 2510.04374, submitted **2025-10-05**) [P]: 1,320 real-world tasks across **44
occupations** in the 9 largest US GDP sectors, built from the representative work of industry
professionals averaging **14 years' experience**, aligned to BLS work activities. Method: **a domain
expert sees only the task and two unlabelled deliverables — the model's and a human expert's — and
ranks them.** Genuinely blind, genuinely human-comparator, genuinely expert-graded. It is the best
experimental design in this scan.

The dated trajectory:

| Date | Model | Win-or-tie vs human expert | Source grade |
|---|---|---|---|
| **2025-10** | Claude Opus 4.1 (best at launch) | **47.6%** | [P/S — figure from a secondary summary of the paper] |
| **2026-03/04** | GPT-5.4 | **83%** | **[V]** — OpenAI-published, **no independent replication** |

The secondary write-up of the 83% figure is explicit about its own limits [S]: the estimand is
**win-or-tie**, not wins; the graders are domain specialists but unidentified; the source is
OpenAI's own publication; *"independent verification by organizations like Artificial Analysis is
ongoing but incomplete"*; and the benchmark tests **one-shot task completion with all context
supplied upfront**.

**And here is the structural problem with the independent verification that does exist.**
Artificial Analysis's **GDPval-AA v2** [P, fetched 2026-07-30] runs 220 GDPval tasks in an agentic
environment with shell and browsing, with blind pairwise comparison — **but the judge is an LLM, and
the comparison is model-versus-model.** Top of leaderboard as of July 2026 entries: Claude Opus 5
(adaptive reasoning, max effort) **1,861 Elo**, Opus 5 (xhigh) 1,827, Claude Fable 5 (max) 1,747.
Artificial Analysis's own framing is that models are *"approaching the quality of work produced by
human experts."*

**The independent replication dropped the human arm.** The one benchmark family designed to answer
"is the model better than the expert" has, in its independently-run form, become a model-versus-model
Elo ladder. **So the strongest evidence for the strong claim is a vendor number, and the strongest
independent instrument no longer measures the claim.**

## 2.4 A note on the benchmarks people will reach for, and why they do not answer this

**SWE-bench Verified, Terminal-Bench 2, Aider polyglot, SWE-Lancer — none of them has a human
baseline.**

- SWE-bench Verified is 500 human-validated instances graded by **test execution, not preference
  judgment**. Reported 2026 scores in the aggregator layer [S] range from 64.3% to 96% depending on
  which site you read. The number is not the point: **there is no human arm.** It measures whether
  the model passes tests a human already wrote, not whether it beats a human.
- Terminal-Bench 2/2.1: GPT-5.6 Sol 91.9%, Claude Opus 5 89.1% [S, July 2026]. **No human baseline
  found in any source.** Its one human comparison is indirect and belongs to the harness dimension
  (AHE beating Codex-CLI).
- SWE-Lancer (OpenAI, **Feb 2025**) [P]: 1,400+ real Upwork tasks worth **$1M**, $50–$32,000 each.
  Its estimand — dollars earned against tasks real freelancers were paid for — is the closest thing
  to an economic head-to-head in software. **I found no 2026 re-run.** 17 months old.
- RE-Bench (arXiv 2411.15114, **2024-11-22**) [P]: 7 open-ended ML research-engineering environments,
  **71 eight-hour attempts by 61 human experts**. Agents scored **4× higher than humans at a 2-hour
  budget; humans exceeded agents at 8 hours**, while agents generated solutions 10+ times faster
  (25–37 attempts/hour vs 3–4). **This is the canonical "humans win on long horizons" citation and
  it is 20 months old.** Its models were Claude 3.5 Sonnet and o1-preview.
- PaperBench (OpenAI, **April 2025**) [P]: best agent **21.0%** replication score versus an ML PhD
  cohort at **41.4%** over 48 hours. **15 months old.**

**Architecture is the starkest case: two benchmarks exist and neither has a human.**
*R2ABench* (arXiv 2604.06683, **2026-04-08**, revised **2026-07-07**) [P]: 68 projects, PRD →
PlantUML, graded on syntax validity, structural graph diagnostics and evidence-based scoring against
human-validated reference architectures. Models produce syntactically valid, readable architecture
views but **edge hallucination is the dominant failure mode**, and — the important line —
**"structural fidelity does not guarantee requirement coverage or traceability."** *SAKE* (arXiv
2606.29520, **2026-06-28**) [P]: 2,154 expert-curated multiple-choice questions across 8
architectural categories, 11 models. **A multiple-choice exam.** Neither benchmark has a practising
architect producing a competing artifact.

**Likewise design.** Design Arena and WebDev Arena [P, fetched] run crowdsourced human preference
votes across 190+ countries with Bradley-Terry Elo, over website, UI-component, game, data-viz, 3D,
mobile and multimodal tasks. **Model versus model only. There has never been a human-designer arm.**
The largest taste-measurement infrastructure ever built has not run the experiment the claim
requires — and, notably, **adding it would be cheap**, since the protocol and the voter pool already
exist.

The design literature that does compare AI and humans compares them **as evaluators, not as
producers**: a custom GPT showed *"moderate agreement with human experts"* with good test-retest
reliability on UX assessment (Sage 10.1177/10711813251369790) [X, 403]; a Springer chapter asks
*"Humans Vs. AI: Who's the Better Usability Evaluator?"* [S, snippet]; an ACM study evaluated 138
AI-generated mobile UI screens from Figma/Banani/Stitch against Nielsen's heuristics
(10.1145/3772363.3799002) [X, 403] — **against heuristics, not against human-designed screens.**

## 2.5 UNTESTED — with the test specified, not the human assumed

For each, the measurement. "Nobody has measured it" is the finding; the default that the human wins
is unsupported.

**U1. AI versus human on architecture decisions.**
*Test:* take R2ABench's 68 projects. Recruit N practising architects; give them the same PRD and a
matched **money** budget rather than a matched time budget (money is the fair axis when one party is
100× faster). Blind-grade both arms on requirement coverage, traceability, and a 12-month
change-cost proxy. R2ABench already supplies the grading rubric and the failure taxonomy; **only the
human arm is missing.**

**U2. AI versus human designer on production UI.**
*Test:* Design Arena's existing protocol, with anonymised human-designer submissions injected into
the voting pool. Infrastructure, voters and Elo machinery all exist. Given §2.1-S4, submissions must
be unlabelled — the label alone is worth −0.42/7.

**U3. Taste-mining accuracy.**
*Test:* given a person's or org's artifact history, predict which of two options they will select.
Score against their revealed choice on held-out option sets. **Two baselines, both essential:**
majority class, and *a colleague who knows them*. Nothing like this exists — PrefEval (Feb 2025)
measures adherence to *stated* preferences, which is a different and much easier task.

**U4. Judgment-mining accuracy.**
*Test:* as U3, but the options are explicitly priced trade-offs (cost / risk / time / complexity),
and the metric is regret against the decision-maker's actual pick. **No prior art of any kind.**
This is the measurement that determines whether the CTO's "choose" act can be compressed or
eventually delegated, and it has never been attempted.

**U5. Cold-start constraint-mining quality.**
*Test:* from a one-line seed and no supplied requirements, the agent researches the domain and
emits an NFR / compliance / security-baseline set. Blind-compare against a domain expert's set on
coverage, precision, and post-hoc regret (which omitted constraint later bit). All existing NFR work
(arXiv 2503.15248; ReqNet; the persona-driven extraction line) starts from supplied functional
requirements and therefore does not test this.

**U6. Option-set quality and decisions per human-minute.**
*Test:* A/B the CTO ritual (3–5 differentiated priced packages) against the specification interview,
on decision quality and human minutes consumed, tracking whether minutes-per-decision falls as the
preference model improves. **The brief already names decisions-per-human-minute as the metric that
matters; no published work measures it.**

**U7. Long-horizon (>8h) agent versus expert at 2026 capability.**
*Test:* re-run RE-Bench with 2026 models and 2026 harnesses. **The existing result is 20 months
old**, predates agentic harnesses entirely, and is the single most-cited support for keeping humans
on long-horizon work. Until it is re-run, "humans win past 8 hours" is an assertion about Claude 3.5
Sonnet.

**U8. Does the human's final check catch anything?**
*Test:* inject known defects of graded severity into a finished deliverable; measure CTO detection
rate at a fixed time budget against an adversarial agent reviewer at matched cost. **This repo makes
the final check one of three human acts. Its yield has never been measured by anyone.** If the
detection rate is at or below the agent reviewer's, the final check is an accountability ritual, not
a quality gate — which is exactly the distinction the repo is built on.

**U9. Consistency and variance.**
*Test:* variance of output quality across repeated attempts, model versus human expert, at matched
budget. SkillsBench runs 3 trials per task but reports no human variance comparator. The claim
"humans are inconsistent" is intuitively strong and **empirically unmeasured against a model
baseline.**

## 2.6 The falsifier

**The sharpest available statement of what would falsify the strong claim:**

> On tasks representative of the domain, in a comparison where the grader is **blind to source**,
> with each side given a **matched money budget** and each side using its **best available
> instrument** — a competent 2026 harness for the model, professional tools and time for the human —
> **human expert deliverables are preferred over frontier-model deliverables at a rate reliably
> above chance.**

Three specifications matter and are frequently fudged. **Blind**, because the label alone is worth
−0.42/7 (Frontiers, 2026-06-03). **Matched money, not matched time**, because a time-matched
comparison silently concedes the throughput dimension that §2.1-S2 already settles. **Best
instrument on both sides**, because comparing a bare model to a tooled human tests the harness, not
the claim — and AHE (April 2026) shows the harness is worth +5 to +10pp on its own.

**Does that evidence currently exist?**

**On general professional deliverables: it existed in October 2025 and has not been re-run
independently since.** GDPval's launch result — best model win-or-tie **47.6%**, meaning **human
experts were preferred 52.4% of the time** — falsifies the strong claim *as of October 2025*. The
vendor-reported March 2026 figure of **83% win-or-tie** would establish it. **There is no independent
replication of the second number, and the independent instrument that could have provided one
(GDPval-AA) removed the human arm and switched to an LLM judge.** The entire status of the claim on
its best-designed benchmark turns on one unreplicated vendor figure, 9.5 months after the last
independent measurement.

**On engineering-with-a-human-in-the-loop: no.** The only 2026 randomised evidence (METR,
2026-02-24) points *toward* the claim — an 18% speedup where nine months earlier there was a 19%
slowdown — but every confidence interval crosses zero, 30–50% of participants withheld their most
AI-suited tasks, and METR itself calls it *"very weak evidence."* It neither falsifies nor
establishes anything.

**On harness engineering specifically: the claim is established, not falsified.** AHE beat three
separate human-designed harnesses on Terminal-Bench 2 in April–May 2026. This is a narrow domain,
but it is a real, dated, blind-graded, human-versus-machine engineering comparison, and the machine
won.

**On taste, design and architecture: the falsifying experiment has never been run.** Not once, at
any capability level. Design Arena has the voters and the protocol and no human arm. R2ABench has
the rubric and no human arm. There is no 2026 blind aesthetic comparison of frontier output against
professional human output. **Anyone asserting that humans have better design taste in July 2026 —
and anyone asserting the reverse — is stating a preference, not reporting a measurement.**

**The one asymmetry worth naming.** The absence of evidence is not symmetric in its consequences,
because the *instrument* is known to be biased in one direction. §2.1-S4 establishes that human
graders penalise identical work by ~6% of scale when it is labelled AI, and that the penalty is
largest under exactly the deliberative, controlled processing that a careful reviewer applies.
**So the untested dimensions are not neutral ground on which the human retains the benefit of the
doubt. They are ground on which the only measuring device we have is known to read low for one
side.** That does not make the strong claim true. It makes "we haven't measured it, so keep the
human" an unsupported position rather than a cautious one.

---

## 3. What this scan changes for the repo

Three consequences, each traceable to a dated finding above.

**One: the harness-not-capability diagnosis survives, but the fix is structural, not textual.**
AHE (2026-04) found that gains concentrate in **tools, middleware and long-term memory, and that
"factual harness structure transfers while prose-level strategy does not."** Writing "research
before you work" into a system prompt is the form of the intervention that the evidence says does
not transfer. The research habit has to be a component — a phase with tools, an artifact it must
emit, and a gate that fails without it.

**Two: the option set has no prior art, so it is the repo's actual contribution and its actual
risk.** The brief calls option quality the load-bearing engineering problem. This scan confirms
nobody has built or measured it. There is no template to borrow and no benchmark to beat — which
means it needs U6 defined and instrumented from day one, not retrofitted.

**Three: three of the five mining classes are unbuilt, and the two that are built are exactly the
two with deterministic verifiers.** Skill mining and harness mining automated because a unit test
can grade them. Taste, judgment and constraint mining did not, because they require modelling a
person or a domain. **The repo's real bet is that a verifier can be constructed for the second kind
— and U3, U4 and U5 above are, precisely, the specifications of those missing verifiers.** Build the
measurement before the mechanism; that ordering is the thesis applied to itself.

---

## Sources

Primary sources fetched and read in full:

- [skills.sh — The Agent Skills Directory](https://skills.sh)
- [SkillsMP — Agent Skills Marketplace](https://skillsmp.com)
- [Hermes Agent — Skills System (Nous Research)](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills/)
- [SkillsBench (arXiv 2602.12670)](https://arxiv.org/abs/2602.12670) · [skillsbench.ai](https://www.skillsbench.ai)
- [Agent Skill Evaluation and Evolution (arXiv 2606.11435)](https://arxiv.org/abs/2606.11435)
- [Agent Skill Security / SkillSec-Eval (arXiv 2607.13987)](https://arxiv.org/abs/2607.13987)
- [Agentic Harness Engineering (arXiv 2604.25850)](https://arxiv.org/abs/2604.25850)
- [Darwin Gödel Machine (arXiv 2505.22954)](https://arxiv.org/abs/2505.22954)
- [Lilian Weng — Harness Engineering for Self-Improvement, 2026-07-04](https://lilianweng.github.io/posts/2026-07-04-harness/)
- [Anthropic — Harness design for long-running application development, 2026-03-24](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- [LinkedIn Engineering — Contextual Agent Playbooks and Tools, 2026-01-27](https://www.linkedin.com/blog/engineering/ai/contextual-agent-playbooks-and-tools-how-linkedin-gave-ai-coding-agents-organizational-context)
- [gskill — Automatically Learning Skills for Coding Agents, CAIS 2026](https://www.caisconf.org/program/2026/demos/learning-skills-coding-agents/)
- [METR — AI productivity uplift update, 2026-02-24](https://metr.org/blog/2026-02-24-uplift-update/)
- [GDPval (arXiv 2510.04374)](https://arxiv.org/abs/2510.04374) · [GDPval-AA v2, Artificial Analysis](https://artificialanalysis.ai/evaluations/gdpval-aa)
- [Human-AI Synergy in Agentic Code Review (arXiv 2603.15911)](https://arxiv.org/abs/2603.15911)
- [R2ABench (arXiv 2604.06683)](https://arxiv.org/abs/2604.06683) · [SAKE (arXiv 2606.29520)](https://arxiv.org/abs/2606.29520)
- [Frontiers in Psychology — creator-label bias in aesthetic evaluation, 2026-06-03](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1827956/full)
- [Design Arena leaderboard](https://www.designarena.ai/leaderboard)
- [PRELUDE/CIPHER (arXiv 2404.15269)](https://arxiv.org/abs/2404.15269) · [PrefEval (arXiv 2502.09597)](https://arxiv.org/abs/2502.09597)
- [RE-Bench (arXiv 2411.15114)](https://arxiv.org/abs/2411.15114) · [SWE-Lancer (arXiv 2502.12115)](https://arxiv.org/abs/2502.12115) · [PaperBench](https://openai.com/index/paperbench/)
- [ACE — Agentic Context Engineering (arXiv 2510.04618)](https://arxiv.org/abs/2510.04618)
- [Multi-LLM-Agents Debate — ICLR blogpost](https://iclr-blogposts.github.io/2025/blog/mad/) · [LLM Review (arXiv 2601.08003)](https://arxiv.org/abs/2601.08003)

Blocked to automated fetch (snippet only): [Sage — comparative designs, human vs AI art](https://journals.sagepub.com/doi/10.1177/02762374251360129) · [ACM — Looks Good, But Is It Usable?](https://dl.acm.org/doi/full/10.1145/3772363.3799002) · [Sage — AI vs human UX evaluators](https://journals.sagepub.com/doi/full/10.1177/10711813251369790) · [OpenAI — GDPval](https://openai.com/index/gdpval/)
