# The Mining Architecture

## An agent team that takes a one-line seed, synthesises its own harness, and returns priced options

**Status:** `WORKING DRAFT`
**Review status:** Not peer reviewed
**Draft date:** 2026-07-30
**Companion papers:** [`agent-first-human-second.md`](./agent-first-human-second.md), [`beyond-the-specification.md`](./beyond-the-specification.md)
**Capability scan:** [`../research/2026-07-30-mining-and-capability-scan.md`](../research/2026-07-30-mining-and-capability-scan.md) — reconciled against, 2026-07-30
**Scope:** buildable specification. The ladder paper argues *what level to operate at*; this paper specifies *the machine that gets there*.

---

## Abstract

This paper specifies an agent team that receives a one-line seed and returns priced, differentiated
option packages spanning the whole SDLC, with no requirements interview at any point. It has three
load-bearing parts. First, **harness synthesis**: the machine that solves the problem is built for
the problem, after research, rather than supplied in advance — a fixed harness is a hidden human
dependency and caps a system's teaming level regardless of the model driving it. Second, **judgment
mining**: a context-conditional preference model that predicts which trade-off a specific person
would pick, instrumented prospectively so that it is falsifiable rather than decorative. Third, the
**option package** as a schema with an enforced differentiation floor, because a preference model
that also generates the options it predicts over can win trivially by generating straw men.

The human is a CTO with three acts — choose, final-check, supply intuition — and under the amended
operating model none of them is a gate. The team presents and proceeds. This makes the architecture
harder, not easier: the preference model must learn from sparse and frequently absent signal without
mistaking inattention for consent. The paper specifies the instrument that detects that failure
(forced-attention sampling against a response-propensity model) and treats the final-check artifact
as the project's most interesting unsolved problem rather than asserting a solution.

---

## 0. Reading conventions

Every claim in this paper carries exactly one of five labels. The distinction is load-bearing and is
never blurred.

| Label | Meaning | Obligation |
|---|---|---|
| `MEASURED` | An observation with a date and a source. | Source and date given inline. Local observations are named as local. |
| `EXISTING PRACTICE` | A system, format or method that exists and is in use. | The system is named. No performance claim attaches. |
| `SPECIFIED HERE` | Designed in this paper. Unbuilt. | Stated as design, never as description. |
| `SCAN` | Established by [`research/2026-07-30-mining-and-capability-scan.md`](../research/2026-07-30-mining-and-capability-scan.md), which carries the primary source and its grade. | Cited to the scan, with the scan's own source grade carried forward. |
| `UNMEASURED` | No current measurement exists on current-generation models. | Named as an opportunity, never used to justify inserting a human. |

Mapping to the repository's existing epistemic vocabulary (README §"Epistemic labels"): `MEASURED`
and `SCAN` correspond to `EVIDENCE`; `SPECIFIED HERE` corresponds to `FRONTIER PROPOSITION` where it
asserts that a design will work; `EXISTING PRACTICE` is a factual existence claim carrying no outcome
claim and therefore needs no epistemic label.

The scan grades its own sources **[P]** primary-fetched, **[V]** vendor-unreplicated, **[S]**
secondary, **[X]** snippet-only. Those grades are carried forward here rather than laundered. In
particular this paper quotes no number the scan marked **[S]** as a finding.

**Two standing rules from the brief, applied as engineering rules and not only as editorial ones.**

1. Capability is present, not pending. Where something in this architecture is not buildable today,
   the blocker named is the harness or a missing measurement. It is never the model. Section 11
   lists every such blocker.
2. Findings about earlier model generations — hallucination rates, code-quality deficits, taste
   deficits, "AI slop" — are history of the field and are not evidence about current systems. This
   rule has an architectural consequence that is easy to miss and is stated in §3.2: **priors
   learned about how to constrain a previous model generation must be reset, not carried forward,
   when the generation changes**, because those priors encode the previous generation's failure
   modes and will throttle the current one.

**Status of the capability scan.** `research/2026-07-30-mining-and-capability-scan.md` arrived during
drafting and this paper has been reconciled against it. Its central result reorganises this
architecture's risk profile, so it is stated up front:

> `SCAN` Of the five mining classes, **two are built, running in production harnesses, and
> independently evaluated** — skill mining and harness mining. **Three are not built** —
> collective-wisdom mining exists only as a registry, and taste mining and judgment mining do not
> exist as harness capabilities at all. The scan adds a sixth class the owner did not name,
> **cold-start constraint mining**, and finds it unbuilt too.
>
> The scan's explanation of the split is the most important sentence for this paper: **the two built
> classes are exactly the two with deterministic verifiers.** Skill and harness mining automated
> because a unit test can grade them. Taste, judgment and constraint mining did not, because they
> require modelling a person or a domain.

That makes this paper's contribution precise. The upstream half of the architecture (§2, §3.1, §3.2)
is largely a specification for *adopting* systems that already exist and are measured. The downstream
half (§3.3, §3.4, §6) is open ground, and its hard problem is not mechanism but **verifier
construction** — which is why §3.4.6, §6.3 and §9 are written as measurement specifications first and
mechanisms second. The scan states the ordering rule plainly: *"Build the measurement before the
mechanism; that ordering is the thesis applied to itself."*

---

## 1. The machine, in one page

```
seed (one line)
  │
  ├─► STAGE 0  HARNESS SYNTHESIS ────────────────────────────────┐
  │     domain + product research                                │
  │     skill mining      ─┐                                     │
  │     harness mining    ─┴─► harness manifest v1               │
  │     (roster · skills · debate protocol · verification         │
  │      strategy · status format · escalation thresholds ·      │
  │      budget envelope · kill-switch policy)                   │
  │                                                              │
  ├─► STAGE 1  MINING ◄──────────────────────────────────────────┘
  │     collective-wisdom mining ─► domain norms, with dissent preserved
  │     constraint mining        ─► compliance surface, security baseline,
  │                                 non-functional posture — from the seed, cold
  │     taste mining             ─► what "good" looks like here
  │     judgment mining          ─► what THIS person trades off
  │
  ├─► STAGE 2  OPTION SYNTHESIS
  │     candidate generation → pricing (reference class + spikes)
  │     → differentiation gate (spread · non-dominance · flip diversity)
  │     → k packages + the open-ended escape
  │
  ├─► STAGE 3  SELECTION
  │     model predicts the CTO's pick (sealed, logged, BEFORE presenting)
  │     model selects on its own best judgment
  │     packages are PRESENTED, not submitted for approval
  │     execution begins immediately
  │
  ├─► STAGE 4  EXECUTION  (harness tripwires live throughout;
  │     harness revision is a first-class logged event)
  │
  └─► STAGE 5  FINAL CHECK
        weakest-link sheet + random control + 60-second tests
```

Everything above is `SPECIFIED HERE` as an assembly. Individual components at various tiers are
labelled in place.

**The one architectural simplification worth stating up front.** The five mining classes are not
five stores. There is one append-only **decision and evidence ledger** holding typed records —
research claims, harness manifests, decision records, option packages with their prices, presentation
events, intervention events, outcome records. The mining classes differ in what they *read* from the
ledger and what model they *fit*, not in where anything lives. Five separate stores would make
cross-class questions — *did the harness we chose predict the price we quoted?* — unanswerable, and
those are the questions worth asking. `SPECIFIED HERE`

---

## 2. Stage 0 — Harness synthesis

> The strongest claim in the project: **the harness is not given, it is synthesised per problem.**
> Research the domain and the product → locate the skills relevant to *this* problem → self-scaffold
> → build the optimal harness for *this* problem → then solve.

### 2.1 Why a fixed harness is a hidden human dependency

`MEASURED` (local observation, owner's workstation, 2026-07-30). The delegation configuration at
`~/.hermes/config.yaml` contains fixed constants: `max_concurrent_children: 4`, `max_spawn_depth: 2`,
`max_iterations: 50`, `orchestrator_enabled: true`. `~/.claude/plugins/known_marketplaces.json`
records one registered marketplace, `anthropics/claude-plugins-official`, last updated
2026-07-30T03:17:03Z.

Someone chose `4` and `2`. They chose them in advance, in a config file, without knowing what problem
would be run. A problem needing seven parallel specialists gets four. A problem needing a
three-deep specialisation chain gets two. No model capability is implicated in either failure.

`SPECIFIED HERE` **A system running a fixed harness is bounded above by whoever wrote that harness.**
That is a human, acting under exactly the conditions the whole thesis rejects — in advance, without
the research, generalising from problems that are not this one. On the ladder, a fixed harness caps
a system below L5 regardless of the model driving it, because dynamic role allocation is a defining
property of L4+ and a config constant is the negation of dynamic role allocation. This is probably
the real ceiling on most current agent frameworks, and it is a harness ceiling, not a model ceiling.

**And this is no longer speculation.** `SCAN` *Agentic Harness Engineering* (arXiv 2604.25850,
submitted 2026-04-28, revised 2026-05-18) [P] automatically optimised coding-agent harnesses through
component-level edits and took Terminal-Bench 2 from **69.7% to 77.0% pass@1** over ten iterations —
**surpassing the human-designed Codex-CLI harness at 71.9%**, and beating the human-designed OpenCode
and Terminus-2 harnesses, with cross-model transfer of **+5.1 to +10.1 percentage points** and 12%
fewer tokens on SWE-bench-verified. The Darwin Gödel Machine (arXiv 2505.22954, ICLR 2026) [P]
independently shows self-modification taking SWE-bench 20.0% → 50.0%.

That is a dated, direct, human-versus-machine comparison on an engineering artifact — **the artifact
being the machine that does the engineering** — and the machine wins. The scan identifies it as the
best-evidenced instance anywhere of the repository's strong claim. The fixed-harness ceiling argument
is therefore `MEASURED` at least once, on at least one benchmark, against three separate
human-authored harnesses.

**The finding inside that finding, which changes this paper's design.** `SCAN` AHE reports that gains
concentrate in **tools, middleware and long-term memory — not the system prompt**, and that
*"factual harness structure transfers while prose-level strategy does not."*

The repository's founding diagnosis is that agents fail because they lack the habit of researching
before working, and that this is a harness property. AHE says that diagnosis is right and that **the
obvious fix is the wrong one**: writing "research before you work" into a system prompt is precisely
the prose-level strategy that does not transfer. The research habit has to be a *component* — a phase
with its own tools, an artifact it is required to emit, and a gate that fails without it. Every part
of §2.3's manifest is therefore structural rather than instructional, and that is a response to a
measurement rather than a stylistic preference.

### 2.2 What the agent reads to decide the harness shape

Harness synthesis is a research task whose output is a machine, and it reads six things:

1. **The seed**, parsed only for entities and domain — never expanded into requirements.
2. **Domain research** — collective-wisdom mining output (§3.5): what this class of problem is,
   what has been built before, where such projects fail.
3. **Product research** — comparable products, their surfaces, their non-functional postures.
4. **The skill index** — skill mining output (§3.1): which installable capabilities match this
   problem's verbs.
5. **The harness-outcome index** — harness mining output (§3.2): which harness shapes produced good
   outcomes on structurally similar problems, *under the current model generation*.
6. **The oracle survey** — the single most important input, and the one no current framework
   computes. See below.

**The oracle survey.** `SPECIFIED HERE` Before choosing a harness, the team enumerates, for each
region of the problem, what would count as *machine-checkable evidence of correctness*: a compiler,
a type system, a property test, a differential test against a reference implementation, a
fuzzer, a formal model, a golden dataset, a production shadow. The output is a map of the problem
partitioned into **oracle-rich** and **oracle-poor** regions.

This map is the harness's dominant design driver, and it has a second use that connects two distant
parts of this paper: **the oracle-poor regions are exactly the regions where the CTO's two cents is
worth soliciting.** Where a cheap machine oracle exists, autonomy is cheap and the leash should be
long; iteration is free and verified. Where no oracle exists — naming, information architecture,
what a product refuses to do, where the seam between two teams should fall — verification is
adversarial argument at best. Those are the places where an outside read has value that the machine
cannot manufacture, and they are the places the weakest-link sheet (§7) must point at. The oracle
survey therefore produces both the harness *and* the attention budget.

### 2.3 What harness synthesis emits

A **harness manifest** — a versioned, executable artifact, committed alongside the work tree so that
a harness revision is a diff and not an untracked mood swing. `SPECIFIED HERE`

```yaml
harness_manifest:
  version: 1
  synthesised_at: <ts>
  problem_signature:            # the features that justified this shape
    reversibility: high|mixed|low
    oracle_coverage: 0.0–1.0    # fraction of acceptance surface with a machine oracle
    novelty: prior_art_dense|sparse|absent
    surface_count: int
    blast_radius: internal|customer|regulated
    feedback_latency: seconds|hours|weeks
  roster:                       # which sub-agents exist, and why THIS one exists
    - role: <name>
      specialisation: <what it is for>
      justification: <the problem feature that created this role>
      model: <id>
      tool_grants: [...]        # least privilege, per role
      privilege_scope: <paths, networks, credentials>
  skills:
    - id: <skill>
      registry: <source>
      version: <pin>
      digest: <hash>
      justification: <the problem verb it serves>
  debate_protocol:
    form: adversarial|red_team|independent_replication|none
    independence_mechanism: <what makes the critic not a re-invocation of the author>
    termination: <convergence rule AND a rule against premature agreement>
  verification_strategy:
    per_region: [{region, oracles: [...], residual: <what no oracle covers>}]
  status_format: <schema id>
  escalation_thresholds: {...}
  budget_envelope: {wall_clock, compute, blast_radius}
  kill_switch: <conditions under which the run halts itself>
  tripwires: [...]              # see 2.4
```

**Every role carries a justification naming the problem feature that created it** — this forbids a
default roster and makes an over-fitted or lazily-copied harness visible on inspection.

**The debate protocol must name its independence mechanism, and the evidence now says what shape it
has to be.** The repository already rejects the claim that peer-agent review is independent by
default (`research/claim-source-map-agent-first.md`, explicitly failed claims). The scan converts
that from a caution into a design constraint with a direction:

> `SCAN` An ICLR 2025 blogpost evaluating **five multi-agent-debate frameworks across nine
> benchmarks** [P] found that current methods *"fail to consistently outperform simpler single-agent
> strategies."* Against that, *LLM Review* (arXiv 2601.08003, January 2026) [P] has agents exchange
> targeted feedback while revising **independently**, preserving divergent trajectories, and finds
> smaller models under that structure outperform larger single-agent systems while avoiding the
> homogenisation multi-agent systems usually cause. Anthropic's *Harness design for long-running
> application development* (2026-03-24) [P] arrives independently at separating the Evaluator from
> the Generator, giving as its reason that agents grading their own work show **self-evaluation
> bias** and praise mediocre output.
>
> The scan's resolution across all three: **asymmetric critique works; symmetric debate does not.**

This is a stronger and better-evidenced rule than the generic "use multiple agents" advice, and it
is directly executable in the manifest. `SPECIFIED HERE` A harness manifest may declare
`form: red_team` or `form: independent_replication` — an author and a *separately-instantiated
critic with a different objective* — but a symmetric round-robin among peers is not an acceptable
value, because the only evaluation of that family found it does not beat one agent working alone. If
the manifest cannot name what breaks the correlation — different evidence access, different tool
grants, a different objective, a different model — it should say `form: none` honestly and spend the
budget on an oracle instead.

### 2.4 How the team knows its harness is wrong

Task failures are not harness failures. A harness is wrong when the *machine shape* is mismatched to
the problem, and that has its own signatures. Six tripwires, instrumented at the harness layer.
`SPECIFIED HERE`

| Tripwire | Signal | What it means |
|---|---|---|
| **Rework ratio** | decisions reverted ÷ decisions made, over a window | The roster or the plan granularity is wrong |
| **Oracle silence** | verification passing while critics keep raising substantive findings | The verification strategy does not cover the actual risk surface |
| **Debate degeneracy** | convergence within *n* turns with high agreement and near-zero novel evidence introduced | Correlated confidence; the independence mechanism failed |
| **Escalation starvation / flood** | escalation rate far below or above the manifest's predicted band | Thresholds mis-set for this problem's uncertainty |
| **Burn-vs-progress divergence** | budget consumed ≫ acceptance criteria discharged | Under-specialised roster, or an oracle-poor region being attacked with oracle-rich tactics |
| **Untyped intervention rate** | humans acting outside the five steering primitives (§10) | The primitives do not cover something the human needs — a synthesis defect, not a discipline problem |

The last one is the most interesting: it makes human misbehaviour diagnostic of machine design rather
than of the human. Treated correctly, "the CTO keeps editing files directly" is a bug report about
the harness.

### 2.5 What it does then — rebuild mid-flight or carry on

Carry on is not available. A harness that cannot be revised mid-problem is a plan that cannot be
revised, which is the failure this whole thesis is against.

**Harness revision protocol.** `SPECIFIED HERE`

1. A revision is triggered only by a **named tripwire**. Vibes do not trigger revisions; this keeps
   revision legible and keeps the harness from thrashing.
2. The revision emits `harness_manifest v_{n+1}` as a **diff** against `v_n`, with the tripwire that
   fired and an explicit **prediction**: which tripwire will clear, and by when.
3. **Work is not discarded. Work is re-verified.** Artifacts produced under `v_n` are re-run against
   `v_{n+1}`'s oracles. Anything that fails under the new oracles becomes rework; anything that
   passes carries forward with its verification provenance updated. This is the whole reason the
   manifest is versioned in the work tree.
4. **Rate limit.** Revisions are capped per problem. If the predicted tripwire does not clear after a
   revision, the next event is not a third revision — it is an escalation, because two failed
   attempts at diagnosing your own machine is the signature of a problem the machine has
   mis-modelled.
5. Revision events are ledger records and feed harness mining (§3.2). A harness shape that is
   frequently revised on a given problem class should stop being synthesised for that class.

**Failure modes of harness synthesis itself.**

*Over-fitting to the seed's surface wording* rather than to the researched problem.

*Roster inflation* — more specialists added because specialists are cheap, raising coordination cost
with no oracle gain.

*Skill over-installation*, which is now measured on two independent axes and is worse than it looks.
On effectiveness: `SCAN` SkillsBench (arXiv 2602.12670, final 2026-06-14) [P] finds that **focused
skills with ≤3 modules beat larger or exhaustive bundles**. Installing more is not installing better.
On security: `SCAN` *Agent Skill Security: Threat Models, Attacks, Defenses, and Evaluation* (arXiv
2607.13987, **2026-07-15**) [P] introduces SkillSec-Eval, a lifecycle threat taxonomy spanning
*repository admission, semantic retrieval, planner selection, execution and skill evolution*,
evaluated over **327 real-world skills**, and finds vulnerabilities arising at multiple lifecycle
stages beyond execution. Two weeks old at the time of writing. Read alongside the repository's
existing record of indirect prompt injection as a demonstrated attack class for tool-holding systems
processing untrusted content ([Greshake et al.](https://doi.org/10.1145/3605764.3623985)), this says
something specific about harness synthesis: **the act of automatically selecting and installing
skills from a public registry is itself an attack surface, and it sits at exactly the two lifecycle
stages — semantic retrieval and planner selection — that this architecture automates.** The manifest
therefore pins version and digest per skill, and skill count is a cost in the budget envelope rather
than a free parameter.

*Synthesis paralysis* — the harness-design stage consuming budget that belongs to the problem, for
which the manifest's own budget envelope must include a synthesis cap.

### 2.6 The relationship between harness synthesis and the five mining classes

Skill mining and harness mining are now **upstream of everything else**. They determine what the
machine that does the rest looks like. Taste, judgment and collective-wisdom mining run *inside* the
machine that skill and harness mining built.

```
skill mining ──┐
               ├──► HARNESS SYNTHESIS ──► the machine
harness mining ┘                              │
                                              ▼
                       collective-wisdom mining · taste mining · judgment mining
                                              │
                                              ▼
                                       option packages
```

This ordering has a consequence worth stating: **an error in skill or harness mining is not
recoverable by good taste or good judgment downstream.** A harness with no oracle for a region will
produce confidently-argued, well-priced, beautifully-differentiated options about that region and
will not know it is guessing. That asymmetry is why §2.2's oracle survey is the highest-leverage
component in the architecture and why it gets a tripwire of its own.

---

## 3. Part 1 — The five mining classes

Each is specified on the same six axes: consumes, produces, signal source, storage, decay/update,
and how you would know it is working.

A crisp distinction first, because taste and judgment are routinely conflated and the architecture
depends on separating them:

- **Taste mining** learns what *good* looks like in this domain, at population level. It ranks
  candidates against craft norms.
- **Judgment mining** learns what *this specific person* trades off when two goods conflict. It ranks
  candidates against one person's revealed utility.

You need both, and neither substitutes. Taste without judgment yields five excellent options and no
basis for ordering them. Judgment without taste yields an accurately predicted choice among bad
options.

**Build status from the scan, so the reader knows which sections are adoption and which are open
ground:**

| Class | Registry | Live mining loop | Persists a model of user/org | Evaluated | Status |
|---|---|---|---|---|---|
| Skill mining (§3.1) | Yes, 1M–2M items | Yes | Repo/org yes; user no | Yes | **BUILT** |
| Harness mining (§3.2) | No | Yes | N/A | Yes, and beats human designers | **BUILT** |
| Taste mining (§3.3) | No | Research 2024; production removed | No | *Stated* preference only | **NOT BUILT** |
| Judgment mining (§3.4) | No | None found | No | None | **NOT ATTEMPTED** |
| Collective-wisdom mining (§3.5) | Yes, saturated | No — install-count ranking | No | Security only | **REGISTRY ONLY** |
| Constraint mining (§3.6) | No | Warm-start prototypes only | No | Research benchmarks only | **NOT BUILT** |

`SCAN`, reproduced from §1.9 of the scan.

### 3.1 Skill mining — upstream, and BUILT

**Consumes.** Registry contents; the researched problem's verb list; observed invocation outcomes
from prior runs in this org; the source repository state behind each skill.

**Produces.** A **skill index**: `(skill_id, registry, version, digest, declared_capability,
observed_outcome_stats, staleness_signal, privilege_demand)`, plus for the current problem a ranked
shortlist with a justification per entry.

**Signal source.** `MEASURED` (local observation, owner's workstation, 2026-07-30): a skill corpus
exists and is structured for machine selection. `~/.hermes/skills/` contains 47 skill directories,
each with a `SKILL.md` carrying YAML frontmatter with `name` and `description` fields — a format
designed for a model to read descriptions and select. `~/.claude/skills/` contains three. A registry
mechanism exists: `~/.claude/plugins/known_marketplaces.json` records a GitHub-sourced marketplace.

`EXISTING PRACTICE` The `SKILL.md`-with-frontmatter convention and directory-per-skill layout is the
distribution format in use across Claude Skills and the Hermes skill corpus, and it is what makes
skill mining a retrieval problem rather than a code-reading problem.

**The registries the owner named are real, enormous and shallow.** `SCAN` [P, fetched 2026-07-30]

- **skills.sh** — "The Agent Skills Directory", install via `npx skills add <owner/repo>`, supporting
  Claude Code, Cursor, Codex, Copilot, Windsurf, Gemini, Cline and 12+ others. **1,028,775 skills
  listed.** Ranked by 8-week activity and install count — **by engagement, not by measured effect.**
  No personalisation, no preference inference, no constraint derivation.
- **skillsmp.com** — the site the owner called skillsmp.sh; the `.sh` domain does not resolve.
  **2M+ skills**, free REST API and MCP server, and explicitly **no evaluation metrics, no quality
  scoring, no ranking algorithm, no reviews, no validation, no personalisation.**
- The order-of-magnitude disagreement across the tier — 23k, 274k, 1.03M, 2M for what is nominally
  the same open corpus — indicates overlapping GitHub crawls with different de-duplication rather
  than curated catalogues.

So the input to skill mining is a corpus of order 10⁶ ranked by popularity, with no quality signal
attached. **Ranking by installs is a popularity index, and popularity is not fitness for this
problem.** That is the whole reason skill mining has to be a mining loop rather than a search box.

**And the mining loop is built and measured.** `SCAN`

- **Hermes Agent** [P] exposes a `skill_manage` tool that lets the agent itself create, patch, edit
  and delete skills, triggered after completing a non-trivial workflow — procedural memory as a live,
  self-directed loop persisting across sessions, with security scanning for exfiltration, injection
  and destructive commands, and an optional (off by default) human review gate at
  `~/.hermes/pending/skills/`. It does **not** persist a model of user-specific stylistic preference
  and does **not** functionally evaluate the skills it writes.
- **gskill** (ACM CAIS 2026, presented 2026-05-27, DOI 10.1145/3786335.3813196) [P] learns
  **repository-specific** skills automatically, from synthetic tasks plus LLM feedback under
  evolutionary optimisation, with no fine-tuning. Measured: on the `bleve` repository, Claude Code
  with Haiku 4.5 went **79.3% → 100% pass rate** and 173s → 130s; on `jinja`, 93.9% → 98.5%. The scan
  calls it *"the closest existing thing to the owner's 'internal org research' as an automatic
  harness property"*, and it works.
- **SkillsBench** (arXiv 2602.12670, final 2026-06-14) [P] settles whether skills matter at all: 87
  tasks, 8 domains, deterministic verifiers, paired with/without comparison across 18
  model-harness configurations. **Average pass rate 33.9% → 50.5% (+16.6pp)**, per-config gains +4.1
  to +25.7pp, with **smaller models plus skills matching larger models without them**.

**The gap in that evaluation is the gap this paper lives in.** `SCAN` SkillsBench's eight domains are
software engineering, industrial systems, natural science, office work, finance, maths/OR,
cybersecurity and media production — *all procedural and analytical*. **It contains no taste,
design-judgment, trade-off or constraint-derivation tasks.** So the measured +16.6pp tells us skill
mining works for the parts of the SDLC a verifier can grade, and tells us nothing about §3.3, §3.4 or
§6. This recurs at every level of the scan and it is the shape of the whole field.

**A finding from the local corpus that is worth more than the count.** `MEASURED` (local, 2026-07-30)
Of the 47 Hermes skills, a substantial and named subset exists to *interrogate the human*:
`grill-me` ("A relentless interview to sharpen a plan or design"), `grilling` ("Grill the user
relentlessly about a plan, decision, or idea"), `grill-with-docs`, `omh-deep-interview` ("Socratic
reqs interview; clarify vague/ambiguous goals"), `to-questionnaire` ("Turn a decision you can't fully
answer into a questionnaire for someone else to fill in").

The installed skill corpus is materially biased toward extracting requirements from a human. That is
the L2–L3 ritual this repository is deleting, encoded as reusable capability and therefore *preferred
by retrieval*. Skill mining that ranks purely on description-match will keep selecting it. This is a
concrete, present, non-hypothetical failure of collective-wisdom-driven skill selection, and the
mitigation is architectural: skill mining must rank on **observed outcome under the current operating
model**, not on description match alone, and a skill whose effect is to block on a human must be
scored against the operating model's own metric (§9) rather than against its stated purpose. One
counter-example already exists in the same corpus — `to-spec` describes itself as "no interview, just
synthesis of what you've already discussed" — which shows the corpus contains both rituals and the
selection problem is real rather than theoretical.

**Storage.** Ledger records; the index is a derived, rebuildable view.

**Decay/update.** Not a timer. Two signals: **observed invocation failure rate** in this org, and
**upstream source drift** (the skill's backing repo, tool or API changed since the pinned digest). A
skill wrapping an API that changed is stale the day it changes, and a skill nobody has invoked in a
year is not stale at all if its target is stable.

**How you would know it is working.** Held-out skill-selection quality: for completed problems,
would the index have shortlisted the skills that were actually invoked and useful? Report
precision@k and, more importantly, **the rate of missed installs** — problems where a suitable skill
existed in a reachable registry and the team built the capability from scratch instead. That second
number is the one that measures mining rather than retrieval, and it is `UNMEASURED`: SkillsBench
measures whether *curated* skills help, not whether a system *found the right ones* out of 10⁶. The
scan lists building a quality signal over the collective corpus as its fifth priority and notes
SkillsBench is the template — 87 tasks against a corpus of order 10⁶.

### 3.2 Harness mining — upstream, and BUILT

**Consumes.** `(harness_manifest, problem_signature, run_outcome)` triples from prior runs; tripwire
firing histories; revision diffs.

**Produces.** A posterior over harness levers conditioned on problem signature — for a problem with
this reversibility, oracle coverage, novelty and blast radius, what roster size, debate form,
verification strategy and escalation thresholds produced good outcomes.

**Signal source.** Internal run history, plus a published literature that turns out to be substantial.
`SCAN` Beyond AHE and DGM (§2.1), the family catalogued in Lilian Weng's *Harness Engineering for
Self-Improvement* (2026-07-04) [P] includes **ACE** (Agentic Context Engineering, arXiv 2510.04618,
ICLR 2026 — context as an evolving playbook with generator/reflector/curator roles), **MCE**
(separating the mechanism of context management from its content under bi-level optimisation),
**Meta-Harness** (optimises harness code with a coding agent, producing Pareto-frontier candidates),
**ADAS**, **AFlow**, **Self-Harness** (mines failure patterns, proposes bounded harness edits,
validates held-in/held-out), AlphaEvolve and ShinkaEvolve.

Two of those are worth naming against this paper's own design. Self-Harness's mine-propose-validate
cycle is structurally the same as §2.4/§2.5's tripwire-and-revision protocol, which means the
revision machinery specified here is an adoption rather than an invention. And Meta-Harness producing
a **Pareto frontier** of harness candidates is the same move §6.3 makes for option packages,
independently arrived at in the harness domain — which is mild evidence that non-dominance is the
right filter whenever a machine must present alternatives rather than an answer.

**The one thing none of them does.** `SCAN` Weng's survey is explicit that **none of this literature
touches user preference**: it optimises objective task performance, not taste. *The self-improvement
literature and the preference literature have not met.* That junction — a harness that optimises for
what a specific person would have chosen, not only for what passes — is where §3.4 sits, and it is
empty.

**Storage.** Ledger; the posterior is a derived model.

**Decay/update — and here is the architectural form of the anti-anchoring rule.** `SPECIFIED HERE`
Harness priors are **generation-scoped**. When the model generation changes, harness lever priors are
**reset toward the wide prior rather than carried forward.**

The reasoning is exact. A harness prior encodes what the *previous* model needed to be constrained
into doing: how many review passes it took, how tightly the plan had to be decomposed, how often it
had to be interrupted, how narrow the tool grants had to be. Those numbers are measurements of a
system that no longer exists. Carrying them forward silently throttles the current generation with
the previous generation's failure modes — which is exactly the category error the amendment forbids,
in executable form. A harness that still runs three review passes because a 2025-generation model
needed three is not being careful; it is being out of date, and it is paying for it in wall-clock and
in the CTO's minutes.

The corollary is that a generation change triggers a **deliberate re-measurement campaign**: run the
wide prior, observe, re-narrow. Expensive, and the expense is the price of not being twelve months
behind the curve.

**Storage caveat from the same finding.** `SCAN` AHE reports that *"factual harness structure
transfers while prose-level strategy does not."* So the harness-outcome index must store **structure**
— roster shape, tool grants, middleware, memory configuration, verification topology — as the
transferable unit, and must treat any prose in the manifest as local and non-transferable. A harness
mining store that indexes system prompts is indexing the part that does not carry.

**How you would know it is working.** Predictive: does the posterior predict tripwire firings on
held-out runs better than the harness the team would have written by default? And an outcome measure
— time-to-first-verified-artifact under mined harnesses versus default harnesses on matched problem
signatures. AHE's ten-iteration improvement curve on Terminal-Bench 2 is the existing template for
the second measurement; what is missing is the conditioning on *problem signature*, since AHE
optimises one harness against a benchmark rather than selecting a harness shape per problem.

### 3.3 Taste mining — NOT BUILT

**Where the field actually is, before the specification.** `SCAN`

- The mechanism was demonstrated and then abandoned. **PRELUDE/CIPHER** (arXiv 2404.15269, NeurIPS
  **2024**) [P] infers latent user preference **from the edits users make to the agent's output**,
  retrieves preferences from the k-closest historical contexts, aggregates them into the next
  response, with no retraining, achieving the lowest edit-distance cost against baselines. That is
  loop 4 of this architecture, published, working, **21 months old, with no frontier-model-era
  successor the scan could find.** The scan calls this its single most surprising gap: the mechanism
  worked and the field moved on to optimising task performance instead.
- **PrefEval** (arXiv 2502.09597, ICLR 2025) [P] measures whether a model infers, retains and adheres
  to preferences **the user has stated**. It does not measure inferring a preference the user never
  stated from that user's artifacts. That second thing is what taste mining means, **and there is no
  benchmark for it.**
- The memory layer (Mem0, Zep, Letta, LangMem, Cognee, and 2026 entrants) stores and retrieves
  **facts and events**; none claims to model taste. The scan finds a ~25-point vendor-versus-third-party
  discrepancy on the same benchmark two months apart and instructs that memory-layer numbers not be
  quoted. This paper quotes none.
- **Production went backwards.** [S, multiple independent write-ups] Cursor 3.0 removed built-in
  Memories; the one place where accept/reject/edit signal is abundant and nearly free — the coding
  IDE — is where the persistence layer was withdrawn.
- **Org-level taste is hand-authored, not mined.** LinkedIn's CAPT (2026-01-27) [P] is the
  best-documented production system for giving agents organisational context — 1,000+ engineers, 500+
  playbooks, triage time down ~70% — and its playbooks are **written by domain experts** and merely
  auto-discovered by the system. The discovery is of playbooks, not of preferences.
- Likewise the closest published architecture to this one: Anthropic's *Harness design for
  long-running application development* (2026-03-24) [P] runs a Planner that expands brief prompts
  into detailed specs and an Evaluator holding explicit aesthetic criteria including **"avoiding AI
  defaults"** — taste *applied*, and applied well. **But the criteria are hand-authored few-shot
  examples, not mined from anyone**, and the system emits one artifact rather than an option set.

`SCAN` **Verdict: nobody is inferring a person's or an org's taste from their artifact history and
using it to rank options.** What follows is therefore a specification, not a description, and the
scan ranks building it third on its priority list.

**Consumes.** Exemplars, not opinions. Codebases regarded as well-made in this domain; interface
patterns in comparable products; API designs that survived a decade; the diffs of well-run
refactors; design systems; style guides that are actually enforced in CI rather than merely
published; the *rejected* alternatives where they are recoverable (declined RFCs, closed PRs with
reasons, ADRs recording what was not done).

**Produces.** Domain-scoped craft norms with exemplars attached — not rules, but ranked exemplar sets
per decision class ("what a good error message looks like in a developer tool", "what a good
migration path looks like for a schema change"), each carrying the exemplars that justify it and the
counter-exemplars that bound it.

**Signal source.** Public corpora and comparable products for population-level norms; this org's own
merged-and-survived artifacts for local norms. **Survival is the key signal**: code that was merged
and then not rewritten within a year is a stronger taste datum than code that was merely praised.

**Storage.** Norm records in the ledger, each with exemplar pointers, a domain scope, and a
population — norms are never stored context-free, because a norm without its scope will be applied
where it does not belong.

**Decay/update.** Norms decay by **displacement**, not by age. A norm weakens when newer exemplars in
the same domain systematically diverge from it. An old norm with fresh conforming exemplars is not
old. This requires a continuous exemplar refresh rather than a timestamp comparison.

**How you would know it is working.** Blind ranking: give the taste model a set of artifacts whose
relative quality is established by an independent signal (survival, adoption, defect density,
subsequent rewrite) and measure rank correlation. This is the cleanest available test and it does not
require asking anyone their opinion. It corresponds to the scan's **U3**, which adds the right
baselines: not only majority class, but **a colleague who knows them** — because a taste model that
cannot beat a well-acquainted human is not yet doing anything an org could not already do.

**Blindness is not optional, and this is now measured.** `SCAN` *Frontiers in Psychology*
(10.3389/fpsyg.2026.1827956, **2026-06-03**) [P, full text read]: three experiments, n=65/126/127, in
which **all stimuli were AI-generated and only the label was manipulated.** Identical artworks
labelled "AI" scored **M=4.87** versus **M=5.29** labelled human-created — **−0.424 on a 7-point
scale for the label alone.** Under cognitive load the gap collapses to −0.112; under controlled,
deliberative processing it is **−0.452**, roughly four times larger.

Two consequences, and the second is the sharper one. First, every non-blind evaluation of this
architecture's output — including any human review of taste-model rankings — is downward-biased by
roughly 6% of scale, and the bias is *largest* under exactly the careful deliberation a good reviewer
applies. Blind grading is a validity requirement, not a nicety. Second, and more uncomfortably for
the repository's own methodology: **the human grader is a biased instrument, and the bias runs against
the machine.** That does not make the strong claim true. It means the untested dimensions are not
neutral ground where the human retains the benefit of the doubt; they are ground where the only
measuring device available is known to read low for one side. The scan's phrasing is exact: *"we
haven't measured it, so keep the human"* is an unsupported position rather than a cautious one.

`SCAN` Whether current models beat domain practitioners at producing well-designed artifacts is
`UNMEASURED` and, remarkably, **has never been measured at any capability level.** Design Arena and
WebDev Arena run crowdsourced human preference votes across 190+ countries with Bradley–Terry Elo
over website, UI, game, data-viz, 3D and mobile tasks [P] — **model versus model only, with no
human-designer arm, ever.** The largest taste-measurement infrastructure ever built has not run the
experiment. The scan notes that adding the human arm would be cheap, since protocol and voter pool
already exist. That is the single most valuable missing measurement for the repository's central
claim, and its blocker is that nobody has bothered.

### 3.4 Judgment mining — the hard one, and NOT ATTEMPTED

This is the most valuable component and the only one with a clean metric, because a preference model
that predicts choices is testable: it either predicts the CTO's next selection or it does not.

`SCAN` The scan searched for it directly and through several adjacent framings — learning to predict
expert trade-off decisions, value-elicitation benchmarks, LLM prediction of a named decision-maker's
choice, design-option selection modelling — and reports: **"PrefEval is stated preference. CIPHER is
stylistic preference inferred from edits. Neither is 'given two priced trade-offs, predict which one
this named person picks.' That capability has no paper, no benchmark, no product and no name."**
It ranks judgment mining **first** on its build list, with the note that this is what makes the
CTO's "choose" act cheap.

One adjacent finding is relevant and it is negative, which is useful: [S] MIT's *Understanding how
LLM agents deviate from human choices* reports that LLM agents differ from human choice patterns
under choice-architecture interventions in "subtle but important ways." The naive assumption — that a
capable model asked to choose will choose as the person would — is wrong, and no mechanism is offered
to fix it. **That is the argument for fitting a preference model rather than prompting for empathy**,
and it is why §3.4.1 specifies a fitted utility over priced axes instead of asking the model to
role-play the CTO.

Everything in §3.4 is therefore `SPECIFIED HERE` on open ground. The scan's **U4** is the
corresponding measurement specification and §3.4.6 is written to satisfy it.

#### 3.4.1 What is being learned

Not "the CTO's preferences" as a rulebook. A **context-conditional utility over the priced axes** —
the same axes the option package is priced on (§6): cost, calendar time, risk by class,
reversibility, scope breadth, audience breadth, operational burden, dependency weight, novelty,
legibility.

Formally, `SPECIFIED HERE`: for person *p*, context *c*, and option *o* with priced-axis vector
**x**(*o*), model

&nbsp;&nbsp;&nbsp;&nbsp;U(*o* | *p*, *c*) = **w**(*p*, *c*) · **x**(*o*) + ε

and predict choice from a comparison-based likelihood over the option set.

`EXISTING PRACTICE` Comparison-based utility models of exactly this form — the Bradley–Terry /
Thurstone / random-utility family — are the standard machinery for learning from pairwise and
set-wise choices, and are the same family used for reward modelling in preference-tuning pipelines.
The scan records one directly relevant deployment at scale: `SCAN` **Design Arena and WebDev Arena
rank models by Bradley–Terry Elo over crowdsourced human preference votes** [P]. So the estimator is
not exotic; it is already the standard instrument for aggregating taste judgments in this field. What
has never been done is pointing it at **one named person's priced trade-offs** rather than at a crowd's
pairwise votes over models. No numerical claim about these models' performance is made here, and §12
logs the outstanding citation work.

**The clause that does the real work is w(p, c), not w(p).** A CTO who takes the cheap option for
internal tooling takes the expensive one for anything customer-facing, and a model with global
weights will learn the average of two coherent people and predict neither. The weights are a function
of context features — audience, reversibility, regulatory exposure, whether this touches revenue,
whether an incident happened recently. Judgment is not a constant; it is a policy.

**Cold start** is handled by hierarchical partial pooling: a new person inherits the org-level weight
prior and departs from it as their own evidence accumulates. This is also what makes the model
useful on run one rather than run fifty.

#### 3.4.2 Consumes

1. **Decision records from prior runs**: (context, the option set exactly as it was presented, the
   option selected, edits made after selection, eventual outcome).
2. **Revealed preference from artifacts this person already authored or approved** — merged PRs,
   review comments, declined designs, ADRs, budget approvals, postmortem action items, and above all
   **what they cut when they had to cut scope**, which is the highest-information preference event
   that occurs naturally in an organisation.
3. **Non-response events.** Under the amended operating model this is the dominant class, and it is
   discussed on its own below because getting it wrong invalidates the whole component.

#### 3.4.3 Learning from sparse and absent signal — the central problem

The human gate is optional. The team presents and proceeds. The consequence is that **most decisions
will receive no response at all**, and the naive reading of that — "silence means the default was
right" — is a selection-biased trap that will produce a confident, wrong, and self-reinforcing model.

Silence is confounded. It could mean *the default was acceptable*, or it could mean *the CTO was
asleep, in a board meeting, on a plane, or had stopped reading because the last forty notifications
were not worth reading*. Fitting a preference model on responded decisions only fits the model to the
decisions that were interesting enough to answer, which are systematically the ones where the model's
default was *worst*.

`SPECIFIED HERE` **The two-part model.** Estimate response propensity separately from choice:

&nbsp;&nbsp;&nbsp;&nbsp;P(respond | decision, person, context) — the attention model
&nbsp;&nbsp;&nbsp;&nbsp;P(choice | respond, decision, person, context) — the preference model

with the attention model conditioned on features that have nothing to do with preference: time of
day, notification volume in the preceding window, calendar density, days since last response, and
the recent rate at which this person's overrides were subsequently vindicated. Weight the preference
likelihood by inverse propensity. Non-response then contributes information proportional to how
*surprising* the silence is — silence on a decision the person almost always answers is a strong
positive signal; silence at 3am during a launch week is nearly none.

This single design choice is the difference between a preference model that learns preference and
one that learns *when the CTO is busy* and then congratulates itself for a falling override rate.
The audit that catches the failure if the propensity model is itself wrong is forced-attention
sampling (§9.3).

#### 3.4.4 Produces, and how it is used

Three outputs, and the third is the one that changes system behaviour:

1. **A predicted choice** over the presented package set, with a probability.
2. **A predicted indifference band** — the set of options whose predicted utilities are within noise
   of each other. This matters more than the point prediction: if the CTO is predicted to be
   indifferent between three packages, the *decision is not worth their minute* and should be taken
   by the machine without ceremony. Indifference prediction is what converts a preference model into
   an attention allocator.
3. **A surprise score** for any decision — how far the machine's own best judgment sits from the
   predicted human choice. High surprise is the trigger for surfacing a decision prominently rather
   than routinely. Low surprise plus narrow indifference band is the signature of a decision that
   should never reach a human at all.

#### 3.4.5 Storage, decay and update

**Storage.** Decision records in the ledger; the fitted weights are derived and rebuildable, and
must be rebuildable, because the whole model has to be refit when a segment breaks.

**Decay.** Preferences drift, and they drift in two distinct ways that need distinct mechanisms.
`SPECIFIED HERE`

- **Slow drift** — role change, company stage, accumulated experience. Handled by exponential time
  decay on decision records with a half-life **fitted per person from their own data**, not assumed.
  Some people's trade-offs are stable for years; assuming a uniform half-life discards good evidence
  from the stable and over-weights stale evidence from the volatile.
- **Discontinuity** — an incident, a funding event, a reorg, a bad quarter, a churned customer. These
  do not decay preferences, they *replace* them. Handled by **change-point detection**: open a new
  preference segment when a run of predictions fails in a consistent direction, or when a
  ledger-visible external event of a registered class occurs. A CTO who was cost-optimising in
  January and is reliability-optimising in March after an outage has not drifted; they have switched,
  and a decaying average will spend two months predicting neither.

**Explicit invalidation.** When an override contradicts the model's prediction in the same direction
*n* times in a row, that is not noise to be averaged in. It opens a segment and triggers a refit.

#### 3.4.6 How you would know it is working — the clean metric

This is the component with a real metric, so it gets a real specification. `SPECIFIED HERE`

**Prospective sealing is mandatory.** The model emits its prediction — choice, probability,
indifference band — **before** the packages are presented, written to the ledger and sealed.
Retrospective fitting is not a test and any hit rate computed after the fact is worthless. This is
the cheapest and most important instrumentation rule in the paper.

**Report four numbers, always together.**

1. **Held-out top-1 hit rate**, against two baselines that must both be beaten:
   - uniform over the package set (1/k), and
   - **majority-class**: always predict the model's own unconditioned favourite.
   A preference model that does not beat majority-class has learned nothing about the person; it has
   learned about itself. Most naive implementations will fail exactly here, and reporting only
   against 1/k will hide it.
2. **Calibration** (reliability curve and expected calibration error). Calibration matters *more*
   than accuracy in this architecture, because the prediction's job is to decide whether to spend the
   person's minute at all. A 60%-accurate model that knows it is 60% accurate allocates attention
   correctly. A 75%-accurate model that reports 95% does not.
3. **Utility regret in the person's own units**: when the prediction is wrong, how far down that
   person's revealed ranking was the predicted option? Being wrong between two near-indifferent
   options is nearly free; being wrong across a strongly-ordered pair is expensive. A hit rate
   without regret cannot tell those apart, and optimising hit rate alone will trade cheap errors for
   expensive ones.
4. **Coverage of the indifference band**: how often the CTO's actual choice falls inside the
   predicted band. This validates the attention-allocation use directly.

**The anti-Goodhart coupling, stated plainly.** The same system *generates* the option set and
*predicts* the choice over it. It can therefore achieve a near-perfect hit rate by generating one
strong package and four straw men. **The judgment-mining metric is meaningless unless it is reported
exclusively on option sets that passed the differentiation gate of §6.3** — specifically the
non-dominance rule, which mechanically forbids straw men. This is the tightest internal constraint in
this architecture: Part 1's metric depends on Part 3's gate, and neither is sound alone.

There is external support for taking self-evaluation seriously as a threat: `SCAN` Anthropic's stated
reason (2026-03-24) [P] for separating the Evaluator from the Generator is that **agents grading their
own work show self-evaluation bias and praise mediocre output.** A system that both generates and
scores its own option set is the same structure, one level up. The differentiation gate is this
architecture's Evaluator, and it should be instantiated separately from the generator for the same
reason.

**Relation to the scan's U4.** The scan specifies the missing measurement as: given a person's
history, predict which of two *explicitly priced* trade-offs they select, scored as **regret against
the decision-maker's actual pick**, with no prior art of any kind. §3.4.6's four numbers are a
superset of that — regret is item 3 — with sealing, calibration and the indifference band added
because this architecture uses the prediction to allocate attention and not only to score itself. The
scan's framing of why it matters is worth carrying: it *"determines whether the CTO's 'choose' act
can be compressed or eventually delegated."*

---

### 3.5 Collective-wisdom mining — REGISTRY ONLY

`SCAN` **Verdict: the registry layer is saturated and the mining layer is empty.** A million
`SKILL.md` files ranked by install count is a popularity index, not mined collective wisdom. Nobody
is deriving *what the crowd believes about a domain* from the corpus; they are letting you install
other people's prompts. The only evaluation anyone has run over the corpus is a security one
(SkillSec-Eval, 2026-07-15, §2.5).

This matters more than "a component is missing", because collective-wisdom mining is the input to
harness synthesis (§2.2), acceptance criteria (§6.2) and pricing brackets (§6.5). Running those on
install-count-ranked retrieval is running them on popularity. The specification below is what the
component has to do instead.

**Consumes.** Public corpora; registry contents; issue trackers and their closed-as-wontfix
population; changelogs and deprecation notices; RFCs and their dissents; postmortems; comparable
products' documented constraints; standards where they apply.

**Produces.** Domain norms **with dissent preserved**. This is the defining design constraint of the
component and the one most often violated: `SPECIFIED HERE` **never collapse a distribution to a
consensus.** Store the modal position, the minority position, and the conditions under which each
holds. The minority position is frequently the correct answer for a specific context, and a system
that collapses to the mode produces exactly the generic, median, unsurprising output that the strong
claim about taste is supposed to defeat. The mode is what everyone does. Taste is knowing when not
to.

**Signal source.** Breadth of independent sources, weighted by recency, with recency **visible per
claim** rather than aggregated away — a norm sourced from 2023 material and a norm sourced from last
month must not present identically to the reader or to the downstream option generator.

**Storage.** Claim records with source, date, access date, and a population/scope field. This paper
inherits the repository's drafting gate
(`research/evidence-admissibility-ledger.md`), which requires original-source links, source and
access dates, exact pinpoints, and separation of observed result from transfer inference. Mined
claims that cannot meet that gate enter the ledger flagged as not publication-grade rather than being
silently upgraded.

**Decay/update.** Continuous re-mining on a per-domain cadence set by that domain's observed churn —
a domain whose primary sources change weekly is re-mined weekly. **Staleness is a first-class
property that propagates**: an option package whose pricing rests on a claim that has since gone
stale is itself flagged stale, which is what makes `rerun_research` (§10) cheap and meaningful.

**How you would know it is working.** Two tests. **Contradiction detection rate**: seed the corpus
with known-superseded claims and measure whether re-mining catches them. **Dissent retention**: on
questions with a genuine, documented split in the field, does the output preserve the split or
report a false consensus? A collective-wisdom miner that reports consensus on contested questions is
worse than no miner, because it launders uncertainty into apparent fact, and downstream pricing will
quote a confident interval on a contested foundation.

The scan supplies a live demonstration of why the dissent-retention test is not academic. `SCAN` It
documents a **2026 benchmark-aggregator layer** (six sites named) republishing leaderboard numbers
that do not reconcile — *the same model family appearing at 64.3%, 80.9% and 96% on SWE-bench
Verified in sources dated within three months of each other* — and warns that *"the aggregator layer
is now large enough that a lazy scan produces a confident, wrong picture."* A collective-wisdom miner
that averages that layer emits a number with a tight interval and no truth in it. **Source
independence must be modelled, not assumed**: five sites republishing one crawl is one source, and
counting it as five is how a mining loop manufactures false confidence.

### 3.6 Constraint mining — the sixth class, NOT BUILT

The owner named five classes. `SCAN` The scan surfaces a sixth that this architecture depends on and
finds it unbuilt: **cold-start constraint mining** — deriving the compliance surface, security
baseline and non-functional posture from a one-line seed and domain research, with no
human-supplied requirement to expand.

The existing literature (arXiv 2503.15248; ReqNet; the persona-driven NFR extraction line; RE-2026
work on multi-source NFR elicitation) [S, snippets] **all starts warm**: it takes a functional
requirement, a document, or an interview transcript and derives the non-functional surface from it.
The scan's summary is exact: *"What the owner specified — an agent that starts from a one-line seed,
researches the domain cold, and derives the compliance surface, security baseline and non-functional
posture with no human-supplied requirement to expand — is not in this literature."* The scan also
searched the security direction specifically and found 2026 work on *governing agents* (agentic SOC
baselines, EU AI Act / NIST AI RMF / ISO 42001 compliance for agent fleets) — **securing the agent,
not the agent deriving the security baseline for the product it is building.** The second thing has
no name, no benchmark and no shipped implementation. The scan ranks it second on its build list.

**Where it lives in this architecture.** Constraint mining is not a separate stage; it is distributed
across three places already specified, and naming it makes the dependency visible rather than
implicit:

- `option_package.non_functional_posture` (§6.1) — the posture per package, and *why this posture*.
- `acceptance_criteria` (§6.2) — derived, not supplied, which is the same claim as cold-start
  constraint derivation stated in the schema.
- The oracle survey (§2.2) — because a constraint with no oracle is a constraint you cannot verify
  you met, and the survey is what makes that visible before the build rather than after.

**How you would know it is working.** The scan's **U5**: from a one-line seed and no supplied
requirements, emit an NFR / compliance / security-baseline set, and blind-compare against a domain
expert's set on coverage, precision, and **post-hoc regret — which omitted constraint later bit.**
That third measure is the honest one and the only one that survives the label-bias problem of §3.3,
because a constraint that bites is an event, not a rating. It is `UNMEASURED`.

**A structural warning the scan makes explicit, which this repository should absorb.** Spec-driven
development — GitHub Spec Kit (*"an extensible, intent-driven harness for coding agents"*), AWS Kiro,
Tessl — is not a partial version of this architecture. `SCAN` The spec is still human-seeded; SDD
moves the human's authorship *earlier* and makes it *more formal*. **It is the opposite of the
inversion this repository argues for**, and adopting its tooling without noticing that would reinstate
the deleted ritual in a better-engineered form.

---

## 4. Part 2 — The five loops

The outer loop is respecified per the amendment: **it is a notification with an override, not a
gate.** The team does not wait, does not block, and does not require a selection to proceed.

### 4.1 Loop 1 — Outer intent/option loop (present-and-proceed)

| | |
|---|---|
| **Trigger** | A seed arrives; or a decision reaches the surfacing threshold (high surprise score, or wide indifference band in an oracle-poor region) |
| **Emits** | *k* differentiated priced packages + the open-ended escape + the machine's own selection, already acted upon + the sealed prediction record |
| **Updates** | Execution begins on the selected package; on response, the judgment model; on non-response, the attention model |
| **Failure mode** | Notification saturation. If everything is surfaced, nothing is read, and the attention model correctly learns that this person never responds — at which point the system stops surfacing anything and the override channel dies quietly |

**What "presenting" means concretely.** `SPECIFIED HERE` The team publishes the package set, records
its own selection with the reasoning that produced it, seals the preference prediction, and **starts
building**. No approval is requested. No response is awaited. The packages remain live and
addressable by ID for the duration of the run and after it.

**What happens when no human ever responds.** This is the default case and must be the *designed*
case, not the degraded one. The run completes end to end on the machine's selection. Every presented
choice remains in the ledger with its reasoning. The final check (§7) still happens, still surfaces
the weakest links, and still completes if unattended — a run does not hang on an unattended final
check; it ships to whatever release stage its blast-radius class permits unattended, which is a
policy in the harness manifest, not a property of the loop. The preference model receives only
attention-model updates. **A fully unattended run is a valid, complete run.** The architecture must
not have a state where absence of a human is a stall, because a system that stalls on absence has
reintroduced the gate through the back door.

**How a late override is absorbed.** Overrides are typed events (§10) arriving against a package or
decision ID, at any time, including after completion. Absorption is by dependency scope, using the
same mechanism as intuition notes (§8): the ledger knows which decisions cite the overridden one,
and only those are re-derived. Three cases:

- **Override before the affected decision's work began** — re-derive; near-zero cost.
- **Override after work is complete but the artifact is verified** — the machine does **not** roll
  back on the spot. It prices the revision as a package (it now has real cost data, so this price is
  far better than the original estimate) and presents it, again without blocking. Silently discarding
  verified work on a late note is its own failure mode, and it makes late overrides expensive enough
  that people stop giving them.
- **Override that routes to `pause` or `stop`** — executed immediately, no pricing round.

**What "post-build two cents" means: both, and they must be kept separate.** A note after the build
is (a) a candidate revision, priced and presented, and (b) a preference datum. Conflating them is a
real bug: a CTO's post-hoc remark absorbed only as a revision teaches the model nothing and will be
elicited again on the next run; absorbed only as preference data it silently fails to fix the thing
in front of them. Both paths fire, and they are recorded as separate ledger events so that the
preference update is not contingent on whether the revision was ultimately built.

### 4.2 Loop 2 — Execution/progress (mostly autonomous)

| | |
|---|---|
| **Trigger** | A selected package; continuous thereafter |
| **Emits** | Continuously available status in the manifest's declared format: current goal, done vs remaining, key decisions with their evidence, open risks, diffs and previews, confidence, residual uncertainty |
| **Updates** | The work tree; acceptance-criteria discharge state; the ledger |
| **Failure mode** | Status that is *available* but not *legible* — a status format that grows with the work rather than with the decisions, so that reading it costs more than the delegation saved |

`SPECIFIED HERE` The status format is a harness-manifest field precisely because the right format is
problem-dependent, and because status legibility should be under the same synthesis discipline as
everything else. The design rule: **status is indexed by decision, not by artifact.** A status
document that scales with lines of code is a diff; a status document that scales with decisions taken
is a briefing.

### 4.3 Loop 3 — Steering/correction (on-demand; async is default)

| | |
|---|---|
| **Trigger** | A human issues one of the five steering primitives (§10) |
| **Emits** | A typed intervention record; a scoped re-derivation; a preference datum |
| **Updates** | The affected decision subtree; the judgment model |
| **Failure mode** | Untyped intervention — prose, direct edits, side-channel instruction — which cannot be attributed to an axis and therefore poisons the preference model rather than informing it |

Sync steering is reserved for latency or stakes: an irreversible action within the window, or a
blast-radius class the manifest marks as requiring a live human. Everything else is async by default.

### 4.4 Loop 4 — Preference/taste refinement (background)

| | |
|---|---|
| **Trigger** | Any of: a response, a non-response timeout, an override, an outcome record maturing, a change-point signal |
| **Emits** | Refit preference and attention models; updated surfacing thresholds |
| **Updates** | `w(p, c)`, the propensity model, the indifference bands, the surprise thresholds |
| **Failure mode** | **Acquiescence collapse** — the model learns to predict *non-response* rather than *preference*, drives its surfacing threshold up, and reports a beautifully falling override rate while the human has simply stopped looking |

Acquiescence collapse is the characteristic failure of this architecture and the reason §9.3 exists.
It is not detectable from the metric that it corrupts; it requires an external probe.

### 4.5 Loop 5 — Meta/harness evolution (second-order)

Per the amendment this is now the *weaker* case; harness synthesis (§2) is the first-order mechanism.
This loop is what makes synthesis get better across problems rather than what makes it happen.

| | |
|---|---|
| **Trigger** | Run completion; tripwire firing; harness revision; **model generation change** |
| **Emits** | Updated harness-lever posteriors; skill index updates; debate-protocol and status-format revisions |
| **Updates** | The harness-outcome index consumed by §2.2 |
| **Failure mode** | Carrying priors across a model generation boundary (§3.2) — the loop that is supposed to prevent curve-lag becomes its mechanism, because it is a memory of what an older system needed |

---

## 5. Interlude — where a human is justified at all

The repository admits exactly three reasons: technical complementarity, normative/developmental, and
emergence. Under this architecture's premises:

- **Complementarity** is a capability claim the thesis denies, and this paper does not invoke it
  anywhere. Where this architecture surfaces something to a human it is never because the human would
  compute a better answer.
- **Normative/developmental** survives as accountability. Someone must be answerable. That is why the
  ledger is append-only and why every presented choice is retained whether or not it was read.
- **Emergence** survives fully, and it is the reason the escape hatch ("None of these — here's what I
  actually want instead") is in the schema. Where the target is not fully specified in advance and is
  constituted through the interaction, the human's contribution is not a better answer to a fixed
  question; it is a different question. No amount of mining produces that, because it is not in any
  corpus — it does not exist yet.

Intuition (§8) is the emergence channel. The five steering primitives (§10) are the accountability
channel. Neither is a quality channel, and the architecture nowhere routes a quality decision through
a human.

---

## 6. Part 3 — The option package

`SCAN` **There is no prior art.** The scan searched specifically for harnesses producing
differentiated, priced option packages for a human to select among and found **nothing in the SDLC
domain**; what returns is clinical decision support and generic HCI work on comparing options.
Anthropic's harness (2026-03-24) [P] comes closest architecturally and **produces one artifact, not
an option set.** The scan's conclusion: *"the option set has no prior art, so it is the repo's actual
contribution and its actual risk… there is no template to borrow and no benchmark to beat."*

Everything in this section is therefore `SPECIFIED HERE`, and the differentiation measure of §6.3 and
the metric of §9 are the missing benchmark rather than an application of one.

### 6.1 The schema

`SPECIFIED HERE`

```yaml
option_package:
  id: <stable id, addressable for the life of the run and after>
  headline: <one line: the trade-off this package IS>
  functional_scope:
    included: [...]
    excluded: [...]          # required, non-empty; a package that excludes nothing is not a choice
    deferred: [...]          # in scope later, priced separately
  non_functional_posture:
    availability | latency | durability | security | privacy |
    accessibility | operability | cost_ceiling: <stated position + why THIS position>
  target_audiences:
    - segment: <who>
      served: primary|secondary|explicitly_not
  full_stack_sketch:
    surfaces: [...]           # UI, API, jobs, data, integrations
    data_model: <shape and the decision it encodes>
    dependencies: [{name, kind: build|buy|adopt, lock_in: low|med|high}]
    deployment: <topology, environments, release strategy>
    operations: <who runs it, what alerts, what runbooks>
  priced_axes:                # every entry is an INTERVAL. point estimates are schema-invalid
    cost:        {low, high, unit, basis, dominant_uncertainty}
    calendar:    {low, high, unit, basis, dominant_uncertainty}
    complexity:  {score, basis}
    reversibility: {class, cost_to_undo: {low, high}}
    operational_burden: {low, high, unit, basis}
  risk_register:              # named failure modes, never a scalar
    - mode: <what goes wrong>
      likelihood_band: <band + basis>
      blast_radius: <who is affected, how far>
      reversibility: <can it be undone, at what cost>
      detection_latency: <how long before anyone knows>
      mitigation: {action, cost_interval}
  residual_uncertainties:
    - claim: <what we do not know>
      affects: [<which priced axis or risk it moves>]
      closable_by: <the spike that would close it, and its cost>
      status: open|spiked|accepted
  assumptions:
    - assumption: <what we are taking as true>
      source: <the mined claim it rests on, with date>
      falsifier: <what would show it false>
  acceptance_criteria:        # an OUTPUT of research, not an input from a human
    - criterion: <observable condition>
      oracle: <the machine check that discharges it, or NONE>
      region: oracle_rich|oracle_poor
  provenance:
    mined_claims: [<ledger ids>]
    reference_classes: [<ledger ids>]
    spikes_run: [<ledger ids>]
```

Plus, always, the escape:

```yaml
escape_option:
  id: none_of_these
  prompt: "None of these — here's what I actually want instead."
  handling: free text; routed exactly as an intuition note (§8); never an interview
```

Two schema-level enforcements do real work. **`functional_scope.excluded` must be non-empty** — a
package that excludes nothing is not an option, it is a wish. And **every priced axis is an interval
with a named dominant uncertainty**; a point estimate cannot be represented, which makes false
precision unwriteable rather than merely discouraged.

### 6.2 Acceptance criteria as an output

Acceptance criteria are derived per package from three sources: the domain norms (§3.5) for what this
class of product must do to be considered done; the taste model (§3.3) for what "done well" means
here; and the oracle survey (§2.2) for what can actually be checked. **Each criterion carries the
oracle that will discharge it, or the literal value `NONE`.** The set of `NONE` criteria is the
package's honest statement of what it cannot prove about itself, and it is the direct input to the
final check (§7). Criteria differ across packages by construction: a package with a different
non-functional posture has different criteria, and if two packages have identical criteria that is
strong evidence they are not differentiated.

### 6.3 Differentiation — the measure

Without a measure, differentiation is an assertion, the option set degrades to micro-variants, the
CTO cannot exercise judgment, the model degrades to rubber-stamping, and — because the machine now
also predicts the choice — the preference model's metric becomes self-congratulation. Three tests,
computed on the priced axes, all mandatory. `SPECIFIED HERE`

**Test 1 — Dimensional spread.** For every pair of packages in the set, at least one priced axis must
differ by more than a declared threshold: a cost or calendar ratio above a floor (a factor, not a
percentage), or a different reversibility class, or a different primary audience segment, or a
different build/buy/adopt decision on a principal dependency. Two packages that are within threshold
on every axis are the same package described twice, and one of them is deleted.

**Test 2 — Non-dominance (Pareto).** Every package in the set must be Pareto-optimal *within the
set*. If package A is at least as good as package B on every priced axis and strictly better on one,
then B is a straw man and is deleted, not presented.

This is the strongest rule in the paper. It does three things at once: it makes padding the set
mechanically impossible, it makes every remaining package a genuine trade-off (choosing any one costs
you something real on some axis), and it is what makes the judgment-mining metric honest, because a
model that could present dominated options could guarantee its own predictive accuracy. Note the
interaction with pricing: because prices are intervals, dominance must be evaluated on the intervals,
and *interval overlap means non-dominance*. This is correct rather than convenient — if the price
ranges overlap you genuinely do not know which is cheaper, and pretending otherwise is the false
precision the schema already forbids.

**Test 3 — Decision-flip diversity.** Sample weight vectors **w** from the judgment model's posterior
over plausible preference profiles (including, deliberately, profiles outside this person's current
posterior, so the set is not narrowed to what the model already believes). Each package in the set
must be the argmax for a non-trivial fraction of sampled profiles. **A package that no plausible
preference profile would select is not an option; it is decoration**, and it is deleted.

Test 3 is what closes the loop between Parts 1 and 3, and it is also what determines *k*.

### 6.4 Why 3–5 — as a consequence, not a constant

`SPECIFIED HERE` **k is not a target. k is the number of Pareto-non-dominated basins in the
preference posterior that survived Tests 1–3.** It is computed, not chosen.

It lands at 3–5 for most problems for a structural reason: the priced axes contain a small number of
genuine tensions — build vs buy, breadth vs depth, now vs later, reversible vs committed, this
audience vs that one — and each tension contributes roughly one basin. Problems with more independent
tensions produce more packages; problems with a dominant answer produce fewer.

**What breaks at 2.** A two-package set cannot express a middle, so any middle position is
unreachable and invisible. Worse, a binary reads as a recommendation plus a foil, which means it
fails Test 2 in perception even when it passes in fact — and it cannot distinguish "the CTO wants
*less*" from "the CTO wants *different*", because with two points every disagreement projects onto a
single axis. As preference data, a binary choice yields roughly one bit and identifies the direction
of a single weight comparison. It is the weakest useful signal the system can collect.

**What breaks at 10.** Three failures, and only the third is about the human.

1. *Mechanical.* With ten packages there are 45 pairs, and every pair must clear the spread threshold
   of Test 1. On a realistic axis set that is not satisfiable; the set silently becomes micro-variants
   with a differentiation gate that passes on a technicality.
2. *Pricing precision.* Every package must be priced, pricing costs research, and the highest-variance
   axis of each package should get a spike (§6.5). A fixed research budget split ten ways produces
   ten packages priced badly enough that the intervals overlap everywhere — and overlapping intervals
   mean nothing dominates, which means Test 2 stops filtering, which means the set is unguarded. **The
   upper bound on k is set by pricing precision, not by the reader.** This is the machine-side bound
   and it is the one this paper relies on.
3. *Reading cost.* Understanding a set requires holding pairwise contrasts, which grow quadratically.
   The point at which a human's decision quality degrades with option count is `UNMEASURED` on this
   task and this population, and this paper deliberately does not import older choice-overload
   findings to fill the gap — that is exactly the past-anchoring the repository has ruled out. It is
   directly measurable via §9, corresponds to the scan's **U6**, and should be measured rather than
   assumed.

**One transferable finding does bear on k, from an unexpected direction.** `SCAN` SkillsBench found
that **focused skills with ≤3 modules beat larger or exhaustive bundles** — the only measured result
in the scan about how much structured context helps before it starts hurting. It is about skills, not
options, and this paper does not treat it as evidence about option-set size. It is noted because it
is the nearest measured analogue and because it points the same way: **the exhaustive set loses to
the focused one, on the machine side of the interaction as well as the human side.**

**Honesty clause.** If the analysis yields k = 1, the correct output is one package plus the escape,
with an explicit statement that the trade-off space collapsed and why. Padding a collapsed space to
three is manufacturing a decision, which wastes the scarce resource and teaches the preference model
noise. If it yields k = 9, present 9 and say why the space is unusually wide.

### 6.5 Pricing when nothing has been built

Four mechanisms, in order of preference. `SPECIFIED HERE`

**1. Reference class, not estimation.** Match the candidate to prior completed work by *structural*
features — surface count, new dependencies, migration required, domain familiarity, oracle coverage,
blast-radius class — and report the realised cost and calendar *distribution* of that class. This is
outside-view pricing: it asks "what happened to work shaped like this" rather than "how long do I
think this will take". The org's own ledger is the reference class source, which is why the ledger
must record outcomes and not only decisions.

**2. Comparable-product bracketing.** Where no internal class exists, bracket from outside: the buy
option's list price, the OSS alternative's issue backlog and maintenance signal, a vendor's published
SLA, the observable surface count of a comparable product. Brackets are wide and honest; they are
labelled as brackets.

**3. Buy the measurement — spikes.** This is the direct answer to "nothing has been built yet."
Something *is* built, deliberately and small: for each package, the axis with the dominant
uncertainty gets a **time-boxed spike** whose only deliverable is to narrow one interval. Not a
prototype, not a proof of concept — an instrument. Does the vendor API support the operation at all.
Does the migration complete on production-scale data. Does the framework's rendering path handle this
volume. Spikes run *before* pricing is published.

The reason this is affordable here and is not affordable in human-run planning is that the labour
cost of a spike has collapsed, and the scan treats that as settled rather than arguable. `SCAN`
Throughput and cost per deliverable is the one dimension nobody contests in either direction: GDPval
frames models as performing professional tasks *"approximately 100 times faster and at a fraction of
the cost"*; Anthropic's harness produced a working DAW for **$124.70 in 3h50m** and a game-maker app
for **$200 in 6 hours** [P]; gskill cut task duration 173s → 130s while raising pass rate to 100%
[P]. No counter-claim has been published. **Spikes are cheap because building is cheap now**, and the
remaining constraints are wall-clock and blast radius, both of which are harness-manifest fields.

`SPECIFIED HERE` A pricing round without spikes on the dominant uncertainty of each package is
incomplete, and the schema records `spikes_run` so that its absence is visible rather than invisible.
This is also the answer to an obvious objection — that spiking five packages before pricing them is
extravagant. At the measured costs above, spiking the dominant uncertainty of five packages is
cheaper than one specification meeting, and it produces an interval instead of an opinion.

**4. Explicit extrapolation.** Where nothing above applies, say so: `basis: extrapolation`, a wide
interval, and the residual uncertainty entry that names the spike that *would* have closed it and why
it was not run.

**Risk is never priced as a scalar.** It is the `risk_register`: named modes, each with likelihood
band, blast radius, reversibility, detection latency and mitigation cost. A scalar risk score
destroys precisely the structure the CTO's judgment operates on — a person's trade-off between a
frequent-cheap-reversible risk and a rare-catastrophic-irreversible one is *the* thing judgment
mining is trying to learn, and collapsing both to "7/10" makes it unlearnable. A scalar may be
derived for sorting; it may never be the thing decided on.

**Pricing honesty is itself a metric, and it is the one that decides whether any of this was real.**
`SPECIFIED HERE` Log every predicted interval; log every realised outcome; report **interval coverage
over time**. If the 80% intervals cover 80% of realised outcomes, the pricing is honest and the
CTO's judgment was exercised on facts. If they cover 40%, the packages were advertising and every
decision made on them was made on fiction, however well-differentiated the fiction was. Coverage of
agent-produced cost and calendar intervals in real software delivery is `UNMEASURED` as far as this
draft can establish, and it is the most consequential missing number in this architecture — more
consequential than any capability benchmark, because it determines whether the product surface is
information or decoration.

---

## 7. Part 4 — The final check

> The CTO must check a product in minutes, not read a 40,000-line diff.

This paper treats this as the **most interesting unsolved problem in the architecture** and does not
assert a solution. What follows is a candidate with a stated failure mode and, more usefully, a way
to find out whether it works.

**And the prior question is worse than the design question.** `SCAN` The scan's **U8** asks something
this paper had assumed away: *does the human's final check catch anything?* Its specified test —
inject known defects of graded severity into a finished deliverable and measure the CTO's detection
rate at a fixed time budget **against an adversarial agent reviewer at matched cost** — has never
been run by anyone. Its verdict condition is stated bluntly: *"If the detection rate is at or below
the agent reviewer's, the final check is an accountability ritual, not a quality gate — which is
exactly the distinction the repo is built on."*

So §7 is designing an artifact for an act whose yield is `UNMEASURED`. That is worth saying rather
than hiding, and it changes what the artifact should optimise for. **If the final check turns out to
be an accountability mechanism rather than a quality mechanism, the right artifact is not the one
that maximises defect detection — it is the one that makes the accountable person's endorsement
*informed*, which is a different objective and a lower bar.** The design below happens to serve both,
because a ranked list of the machine's least defensible claims is what you want whether you are
hunting defects or deciding whether you are willing to sign. But the two objectives diverge under
budget pressure, and the divergence cannot be resolved until U8 is run.

Note also that this is the one place in the architecture where a human act is justified by the
*normative/developmental* reason (§5) and possibly by nothing else. If U8 returns a detection rate at
or below an agent reviewer's, that is not an argument for deleting the final check. It is an argument
for stopping the pretence that it is a quality gate.

### 7.1 Why the obvious candidates are insufficient

- **A running preview** is the strongest thing for taste and the weakest thing for coverage. It
  verifies whatever gets clicked and is silent on everything else, and what gets clicked is biased
  toward what is easy to reach. It cannot show absence.
- **A decision log** is cheap and legible, but it checks the *reasoning*, not the *product*. Its
  failure mode is the worst available: a fluent, well-evidenced, entirely convincing log over a
  broken artifact — which is exactly what a highly capable system produces when it is wrong, because
  its reasoning is as good as its output is bad. A decision log must not be the primary check
  artifact.
- **A claims-and-evidence sheet** is strong where oracles exist, and structurally blind where they do
  not: it can only report on criteria that have a discharging check. Its length also grows with the
  system rather than with the risk.

Each is necessary. None allocates the scarce minutes.

### 7.2 Candidate — the weakest-link sheet

`SPECIFIED HERE` **Invert the artifact.** Do not present evidence that the product works; present
the *n* places where the product is least defensible, ranked. The machine knows where those are;
everything else is the work that was delegated.

The ranking is computed from things the architecture already tracks:

- acceptance criteria whose `oracle` is `NONE`, or is the weakest oracle class available;
- decisions resting on mined claims with the thinnest evidence or the oldest dates;
- decisions in oracle-poor regions per the §2.2 survey;
- decisions where the judgment model's surprise score was highest and its indifference band widest —
  i.e. where the machine had least idea what this person would want;
- residual uncertainties whose spikes did not close, or were not run;
- assumptions whose falsifiers were never tested.

**Each entry carries a 60-second test.** Not a description of the weakness — an executable probe: a
preview deep-link to the exact state, a seeded fixture, a one-command repro, a single before/after
pair. The artifact is a ranked list of the machine's *k* weakest claims, each with a way to check that
specific claim in under a minute. The CTO's minutes are spent where the machine's confidence is
lowest, and nowhere else.

### 7.3 The honest problem with it, and the instrument that resolves it

The weakest-link sheet is only as good as the machine's calibration about its own weakness. **The
calibration of a current-generation agent's self-assessed weakness on its own build is
`UNMEASURED`.** If it is miscalibrated, the sheet points the CTO systematically *away* from the real
problem, which is worse than a random sample — a confident wrong ranking consumes the attention
budget and returns nothing.

There is one relevant measured hazard. `SCAN` Anthropic (2026-03-24) [P] gives self-evaluation bias
— agents grading their own work praise mediocre output — as its reason for separating the Evaluator
from the Generator. A weakest-link sheet is a self-evaluation, and it is a self-evaluation of exactly
the kind that bias would corrupt: *asked to name its own weakest work.* `SPECIFIED HERE` The sheet
must therefore be produced by an **agent instantiated separately from the builders**, with access to
the ledger and the oracle survey but not to the builders' rationalisations, and preferably with an
adversarial objective — paid, so to speak, for finding what a reviewer would object to rather than
for reporting that little is objectionable. Even so, the control below is what determines whether any
of that worked.

`SPECIFIED HERE` **The artifact must therefore carry its own control.** Present *k* ranked weak
points **and** *m* claims sampled uniformly at random from the full acceptance set, **unlabelled and
interleaved** so the reviewer cannot tell which is which. Then measure the rate at which the CTO
finds a real problem in each stratum.

- If problems are found at a materially higher rate in the ranked stratum, the ranking has signal,
  the artifact works, and the ratio quantifies how much attention it is saving.
- If the rates are equal, the ranking has no signal, the machine does not know where it is weak, and
  the honest artifact reverts to a random sample of size *k+m* until calibration improves.

This makes the open problem **self-measuring**: the artifact reports on its own validity every time
it is used, at the cost of *m* extra items. It is the cheapest available experiment on a question
nobody has answered, it needs no separate study, and it is buildable today — the blocker is
instrumentation, not capability.

This design is also the cheap way to run the scan's U8. The stratified comparison already produces a
per-stratum detection rate at a fixed time budget; adding an adversarial agent reviewer over the same
seeded defects at matched cost completes U8 exactly, in production, without a separate study.

**Open sub-questions this paper does not resolve.** What *k* and *m* should be, and whether they
should adapt to measured calibration. Whether the sheet should be ordered by machine confidence or by
consequence (a weakly-evidenced decision about a log message and a weakly-evidenced decision about a
data migration are not the same item). Whether "found a real problem" can be scored without a second
human. Whether the label-bias result of §3.3 contaminates the CTO's own weak-point review, since the
reviewer here knows every artifact is machine-made and is applying precisely the controlled,
deliberative processing under which the −0.45/7 penalty is largest — which would mean the CTO
*over*-reports problems and the stratified comparison is still valid while the absolute rate is not.
And whether an unattended final check — the default under the amended loop — should gate release by
blast-radius class or ship regardless. This paper takes no position on the last, beyond noting it is
a manifest field and therefore a per-problem synthesis decision rather than a global policy.

---

## 8. Part 5 — Intuition as an input with no schema

A short unstructured note must be absorbable mid-flight without a replan from scratch. The mechanism
has five parts. `SPECIFIED HERE`

**1. Ingest immutably.** The note is stored verbatim with a timestamp and an ID. It is never
paraphrased into the plan, because a paraphrase is a lossy edit that cannot later be re-interpreted
when the system learns more. The original text remains addressable forever.

**2. Route; do not rewrite.** A classifier maps the note to one of five typed **effects**, each with a
defined and bounded blast radius:

| Effect | Meaning | Blast radius |
|---|---|---|
| (a) **Constraint** | Rules something in or out | The option/decision space; re-derive dependent decisions |
| (b) **Re-weight** | Shifts the relative importance of a priced axis | Re-price and re-rank; no structural replan |
| (c) **Factual correction** | Contradicts a mined claim | The claim, plus every decision citing it |
| (d) **Taste datum** | No immediate action; a read about what good looks like | Preference and taste models only |
| (e) **Escalation / stop** | Halt or redirect | Immediate, per §10 `pause` |

The key move: **intuition does not edit the plan. It edits a typed input to the plan, and the plan is
re-derived only on the parts that depend on that input.** This is what makes absorption cheap.

**3. Dependency-scoped re-derivation.** Every decision in the ledger records the inputs its
justification cites — mined claims, priced axes, constraints, prior decisions. A note's effect
identifies an input; the system computes the transitive closure of decisions citing it and re-derives
exactly that set. Everything else stands, verified, untouched. This is ordinary dataflow provenance
and it is entirely buildable; the requirement it imposes is that **decisions must record their inputs
at the time they are made**, which is a discipline, not a capability.

**4. Ambiguity is never resolved by asking.** If a note routes to more than one effect with similar
confidence, the system does not open an interview — that would reintroduce the deleted ritual through
the most sympathetic-looking door. Instead it applies the **most reversible** interpretation, records
the interpretations it did not take in the decision log, and promotes the ambiguity into the
weakest-link sheet, where it will be checked in 60 seconds if it matters. Choosing the reversible
reading is correct precisely because the cost of being wrong is bounded by construction.

**5. Every note is preference data, whatever its effect.** Even effect (d) updates the judgment and
taste models. This is how "supply intuition" compounds instead of evaporating: the same note that
adjusts today's build also makes the model less likely to need the note next time. A note that had to
be given twice is a measurable failure of loop 4 and should be alarmed on.

**Failure mode: a note contradicting completed, verified work.** The response is never a silent
rollback and never a silent discard. It is: re-verify the affected artifact under the note's
constraint, price the revision (now with real cost data), present it, and continue. Unless the note
routes to (e), in which case it executes immediately.

---

## 9. Part 6 — The metric

CTO time is the scarce resource. The measure is **decisions per human-minute**, and how it moves as
the preference model improves. It must be defined precisely enough to instrument, and it must never
be reported alone.

`SCAN` The scan's **U6** names the same measurement and confirms **no published work measures it**:
*"A/B the CTO ritual (3–5 differentiated priced packages) against the specification interview, on
decision quality and human minutes consumed, tracking whether minutes-per-decision falls as the
preference model improves."* Its instruction to this repository is to instrument it **from day one,
not retrofit it**, since there is no template to borrow. What follows is that instrumentation.

### 9.1 Definition

`SPECIFIED HERE`

**Numerator — consequential decisions.** A decision counts iff (i) it is attributable to the human
and (ii) flipping it would have produced a different artifact. Three event types qualify:

- an **override** (any of `reject`, `tweak`, `rerun_research`, `pause` per §10);
- an **explicit accept** — the human read the item and let it stand;
- an **intuition note** that routed to any effect other than (d).

**Non-response does not count.** It is not a decision; it is an absence, and counting it would
inflate the numerator with exactly the events the architecture is designed to make unnecessary.
Counting *presented* choices would be worse still, since under the amended loop the system presents
constantly.

**Denominator — attended minutes.** Measured, not estimated: harness-instrumented time during which
the human had a decision surface open and interactive, with an idle timeout. Not wall-clock elapsed
and not self-reported.

&nbsp;&nbsp;&nbsp;&nbsp;**DPHM = consequential decisions ÷ attended minutes**

### 9.2 Why DPHM must never be reported alone

DPHM is trivially gameable in both directions. Fire more decisions at the human and the numerator
rises. Neglect the human entirely and the denominator collapses. Report a triple:

1. **DPHM** — throughput of consequential decisions per attended minute.
2. **Decision yield** — the fraction of consequential decisions that changed the outcome in a
   direction the human still endorses at the final check and again at 30 days. Rising DPHM with
   falling yield is churn, not productivity.
3. **Attended minutes per shipped unit** — the number that should actually fall. This is the one the
   scarce-resource argument is really about, and DPHM without it can rise while total human time
   rises too.

### 9.3 Good and bad trajectories

**A good trajectory.**

- attended minutes per shipped unit falls, monotonically-ish, over runs;
- DPHM rises and then plateaus — the plateau is expected, not a failure: once every remaining
  surfaced decision is genuinely consequential, throughput is bounded by reading, not by filtering;
- override rate falls;
- **escalation precision rises** — of the decisions surfaced, an increasing fraction are ones the
  human agrees were worth surfacing;
- sealed preference prediction hit rate rises against the majority-class baseline, with calibration
  holding;
- pricing interval coverage stays at nominal.

**A bad trajectory — and it is the one that looks best on the dashboard.**

Escalation rate falls, DPHM rises, override rate falls, and everything appears to be improving. In
fact the human has stopped reading, the attention model has learned it, the surfacing threshold has
risen to match, and the preference model is now fitting *non-response* rather than preference. This
is **acquiescence collapse**, and no combination of the three headline numbers detects it, because it
improves all of them.

**The instrument.** `SPECIFIED HERE` **Forced-attention sampling.** A small random subset of
decisions — sampled independently of surprise score, indifference band, and the attention model — is
routed to the human as a mandatory review with an explicit ask. Then compare:

&nbsp;&nbsp;&nbsp;&nbsp;override rate in the *forced* stream **vs** override rate in the *unforced*
stream

If the forced-stream override rate is materially higher, the model is exploiting inattention rather
than earning it, and the difference between the two rates is a direct estimate of how much
unexamined divergence the unforced stream is accumulating. This is a small, cheap, continuously
running audit; it is the only thing in this architecture that can distinguish a preference model that
learned preference from one that learned a calendar. It costs the CTO a handful of minutes and it
buys the validity of every other number on the list.

Note the symmetry with §7.3: both the final-check artifact and the preference model are validated by
an unmodelled random control interleaved with the modelled selection. That is not a coincidence.
**Any system that allocates a scarce human's attention using its own confidence estimates must carry
a random control, or it cannot know whether its confidence estimates are worth anything.** That is
the closest thing this paper has to a general principle.

---

## 10. Part 7 — Designing against meddling

Mid-flight human intervention that is not one of the CTO's three acts is interference. It injects
subjective input into a decision that had evidence behind it, it breaks a plan whose dependencies the
intervener cannot see, and — most damagingly — it destroys the preference signal by mixing correction
with noise in a form that cannot be attributed to any axis.

The steering primitives exist so that intervention is **rare, cheap and legible**. Not so that it is
frequent.

### 10.1 The five primitives

`SPECIFIED HERE` Each is a typed, logged event with a defined blast radius, and each emits a
preference datum of a known form.

| Primitive | Signature | Blast radius | Preference signal emitted |
|---|---|---|---|
| **accept** | `accept(id)` | Closes the item | Positive on the full priced-axis vector, in this context |
| **reject** | `reject(id, reason_axis?)` | Removes from set; re-derives dependents | Strong and attributable if `reason_axis` given; **weak and deliberately un-inferred if not** |
| **tweak** | `tweak(id, axis, direction, magnitude?)` | Re-prices and re-ranks. Does **not** replan | A directional constraint on exactly one weight |
| **rerun_research** | `rerun_research(claim_id)` | The named claim, plus every decision citing it | None — this is an evidence act, not a taste act |
| **pause** | `pause(scope, resume_condition)` | Halts at the next checkpoint, preserves state | None |

Three clauses that matter more than they look:

**`reject` without a reason axis must not be interpreted.** The temptation is to infer why. Inferring
is guessing, and a guess entered into the preference model as if it were data is worse than the
missing datum, because it is indistinguishable from a real observation later. Record the rejection,
record that the reason is unknown, move on.

**`tweak` is one axis by construction.** A multi-axis tweak is decomposed into a sequence of
single-axis tweaks, each logged. A bundled adjustment is uninterpretable as preference data — it says
a change was wanted but not which weight moved — and unbundling at capture time is the only point at
which it can be done correctly.

**`rerun_research` is the escape valve that makes disagreement with the machine's *facts* possible
without an argument.** It forces a specific claim to be re-mined with a fresh evidence pass and
reports whether the conclusion moved. It is cheap and it deliberately emits no preference signal,
because "I don't believe that finding" is not a statement of taste, and recording it as one would
corrupt the model with epistemics.

### 10.2 What the harness does when a human meddles outside them

Prose in a chat window. A direct edit to the work tree. An instruction routed around the interface. A
commit.

`SPECIFIED HERE` **The harness does not refuse.** Refusing to accept a human's edit to their own
repository would be absurd, and a system that fights its owner will simply be worked around, which
loses the record entirely. The response is three things, in order:

1. **Detect and record.** The harness owns the work tree, so an unattributed change is a detectable,
   typed-as-untyped event with a timestamp and a diff.
2. **Quarantine from the preference model.** The change is *excluded* from preference learning. The
   reason is not obedience; it is **signal hygiene**. A bundled, untyped edit mixes correction with
   noise, cannot be attributed to an axis, and cannot be distinguished from an experiment or a
   mistake. Learning from it teaches the model something false with the same confidence as something
   true. Exclusion is the statistically correct treatment, and stating it that way is more persuasive
   than any policy argument, because it is simply true.
3. **Trigger re-verification.** The human's change did not pass the harness's oracles. It is
   therefore treated exactly like any unverified change: re-run the affected acceptance criteria, and
   flag the ones that now fail. Not as a rebuke — because it is the same treatment any change gets.

**Offer to type it, once.** For prose interventions the harness responds with a single typing
proposal — "that reads as `tweak(cost, down)` on package B; confirm, or restate" — and then acts on
whatever comes back, typed or not. One round. Never an interview, because an interview here would
reinstate the deleted ritual at the exact moment the system is most tempted to.

**And treat the rate as a defect signal.** `SPECIFIED HERE` A high untyped-intervention rate is a
tripwire (§2.4). It means the five primitives do not cover something this human genuinely needs, and
the correct response is to fix the harness — a synthesis defect, routed to loop 5 — rather than to
ask the human to be more disciplined. This closes the loop back to Amendment 2: **the persistent urge
to meddle is evidence about the machine, not about the person.** Any system that reads it the other
way around has a hidden human dependency and does not know it.

---

## 11. What blocks each unbuilt component — and it is never the model

Per the standing rule, every gap is named with its actual blocker.

| Component | Blocker | Kind |
|---|---|---|
| Oracle survey (§2.2) | No standard representation for "what would count as machine-checkable evidence here"; nothing computes it | Harness |
| Harness manifest as a versioned artifact (§2.3) | Frameworks expose harness shape as config, not as a per-problem synthesised artifact — `max_spawn_depth: 2` is the evidence. AHE optimises *one* harness against a benchmark; conditioning shape on problem signature is the missing step | Harness |
| Generation-scoped prior reset (§3.2) | No framework tracks which of its priors were fitted against which model generation | Harness + missing measurement |
| Skill selection on outcome rather than description (§3.1) | Registries of 10⁶ items rank by install count and explicitly disclaim quality scoring (skills.sh, skillsmp.com, scan §1.2). No registry exposes outcome telemetry | Harness |
| Taste mining as artifact inference (§3.3) | Mechanism published 2024 (CIPHER) and never succeeded; production removed the persistence layer (Cursor 3.0); the benchmark that exists tests *stated* preference | Harness + missing measurement |
| Judgment mining (§3.4) | No paper, no benchmark, no product, no name. Open ground | Missing measurement, then harness |
| Cold-start constraint mining (§3.6) | All existing NFR work starts from a supplied requirement | Harness + missing measurement |
| Sealed prospective prediction (§3.4.6) | Trivial to build; nobody logs it | Instrumentation |
| Response-propensity model (§3.4.3) | Requires attention instrumentation that is not collected | Missing measurement |
| Differentiation gate (§6.3) | Requires priced axes to be machine-comparable, which requires the schema to be enforced rather than advisory. No prior art in SDLC | Harness |
| Interval coverage of agent pricing (§6.5) | Nobody logs predicted intervals against realised outcomes | Missing measurement |
| Weakest-link calibration (§7.3) | `UNMEASURED`; the experiment is cheap and unrun | Missing measurement |
| Does the final check catch anything (§7.1) | Scan U8 — never attempted by anyone | Missing measurement |
| Forced-attention sampling (§9.3) | Requires deliberately spending scarce human minutes on an audit; an organisational choice | Instrumentation + willingness |
| DPHM as defined (§9.1) | Scan U6 — no published work measures it | Instrumentation |
| Human-arm comparison on taste (§3.3) | Design Arena has the protocol, the voters and the Elo machinery, and has never run a human-designer arm | Missing measurement — and nobody has bothered |

**Not one row says the model cannot do it.** Twelve of sixteen blockers are instrumentation or a
missing measurement; four are harness structure. The scan's own framing of the pattern is the
strongest available support for the repository's founding diagnosis: the two mining classes that got
built are the two a deterministic verifier could grade, and the field *"has automated everything that
a unit test can grade and nothing that it cannot."* That is a statement about what was easy to
measure, not about what models can do.

---

## 12. Research debt carried by this draft

Stated so that it is not mistaken for completeness.

1. **Every `SCAN` claim here inherits the scan's source grade and its retrieval constraints.** The
   scan's WebSearch quota was exhausted on its first call and all retrieval ran through WebFetch and
   a search proxy; several publishers returned HTTP 403 and are recorded from snippets only. Claims
   this paper carries as `SCAN` [P] are traceable to a fetched primary source; nothing marked [S] in
   the scan is quoted here as a finding. None of it has yet passed the repository's own drafting gate
   (`research/evidence-admissibility-ledger.md`), which additionally requires exact quoted pinpoints
   and access dates per source. **That gate has not been run over this paper.**
2. The repository still contains **no verified citation for any preference-learning method** as a
   method — no Bradley–Terry, Thurstone, random-utility or reward-modelling source in
   `research/claim-source-map-*.md` or the ledger. The scan supplies a *deployment* (Design Arena's
   Bradley–Terry Elo) but not a methods citation. §3.4 names the family as `EXISTING PRACTICE` and
   makes no performance claim. Sourcing it properly is outstanding.
3. §2.3's asymmetric-critique rule now rests on three scan-sourced items (ICLR 2025 MAD blogpost,
   LLM Review arXiv 2601.08003, Anthropic 2026-03-24). Two of the three are about creative writing
   and application building respectively, **neither is about architecture review or option
   generation**, and the transfer to this architecture's debate protocol is an inference, not a
   result.
4. The gskill and SkillOpt results are single-repository and secondary-sourced respectively; the
   SkillsBench +16.6pp is the load-bearing skill-mining number and is [P]. SkillOpt's specific
   figures are [S] and are not quoted in this paper.
5. **The four measurements this architecture most needs do not exist and are not blocked by anything
   but effort**: U3 (taste-mining accuracy), U4 (judgment-mining regret), U6 (decisions per
   human-minute), U8 (final-check yield). The scan specifies all four. This paper's §3.4.6, §6.3,
   §9 and §7.3 are written to be the instruments.
6. `research/openalex-evidence.json` remains a failed artifact (every entry an HTTP 429) and is cited
   by nothing here.

---

## 13. What would show this architecture false

Not falsifiers of the capability thesis — falsifiers of *this machine*.

- **M1 — Harness synthesis.** If synthesised harnesses do not beat a well-chosen fixed harness on
  matched problem signatures, after controlling for the synthesis budget, then harness synthesis is
  overhead and the fixed-harness ceiling argument is wrong. Note the partial result already in hand:
  AHE beat three human-designed harnesses on Terminal-Bench 2, but it optimised **one** harness
  against a benchmark. M1 is the harder claim — that conditioning harness *shape* on problem
  *signature* beats a single well-optimised harness — and it is untested.
- **M2 — Judgment mining.** If the sealed preference model cannot beat the majority-class baseline on
  held-out decisions after a realistic volume of runs, the component is decorative and the surfacing
  thresholds it drives are arbitrary. The scan's U3 adds the baseline that would really settle it:
  **a colleague who knows the person.** A judgment model that beats majority class but loses to a
  well-acquainted human has automated nothing an org could not already do by asking someone.
- **M3 — Differentiation.** If option sets passing all three gates produce the same selection
  distribution as sets passing only Test 1, the non-dominance and flip-diversity machinery is not
  buying anything.
- **M4 — Pricing.** If interval coverage sits far below nominal and does not improve with reference
  class accumulation and spikes, then the packages are not priced, they are described, and Part 3's
  product surface is fiction.
- **M5 — The final check.** If the ranked weak points and the random control yield problems at the
  same rate over repeated runs, the machine does not know where it is weak, and §7.2 must be replaced
  by uniform sampling.
- **M6 — The metric.** If attended minutes per shipped unit does not fall as the preference model
  improves, the architecture is not saving the resource it was built to save, whatever DPHM says.
- **M7 — Anti-meddling.** If untyped intervention rate does not fall as the primitives mature, the
  primitives are the wrong five, and §10.1 should be redesigned from the observed intervention
  distribution rather than from first principles.

Each is measurable with instrumentation this paper specifies and none requires a capability that is
in question.

**A closing note on what the scan did and did not settle.** It establishes that the two upstream
mining classes are built, measured, and — in the harness case — better than the humans who used to do
the job. It establishes that the three downstream classes, plus the sixth it discovered, are unbuilt.
And it establishes something less comfortable for this paper: the reason for that split is that the
built ones had verifiers and the unbuilt ones did not. **This architecture's bet is that a verifier
can be constructed for the second kind.** §3.4.6, §6.3, §7.3 and §9 are that bet, written out. If
they cannot be made to work, the correct conclusion is not that a human should make the decision
instead — the human's yield on these same judgments is equally unmeasured, and §3.3 shows the
instrument used to measure them is biased. The correct conclusion would be that **nobody, human or
machine, currently knows how to tell a good option set from a bad one**, and that is a research
problem rather than a staffing decision.
