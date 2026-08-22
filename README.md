# Agentic Startup Accelerator (F28)

A multi-agent reference implementation for structured startup acceleration. The system decomposes early-stage company development into five specialized operating domains: market validation, product strategy, growth experimentation, financial discipline, and founder-level synthesis. These agents share evidence through explicit tools and memory, are coordinated by an orchestrator, and remain behind a human approval boundary for consequential decisions.

This repository is designed for education, research, startup-program design, founder support, and multi-agent architecture study. It does not guarantee product-market fit, fundraising success, growth, profitability, or company survival, and it does not replace qualified legal, financial, tax, employment, security, regulatory, or domain-specific advice.

## What this system does

Startup acceleration is not one task. A company can have strong product ideas but weak evidence of demand, promising demand but poor economics, or attractive metrics built on experiments that cannot scale. F28 separates these concerns into specialist agents so that each recommendation can be reviewed against its own evidence.

The system is intended to help organize:

- market hypotheses and validation evidence
- customer/problem assumptions
- product positioning and prioritization
- growth experiments and learning loops
- core startup metrics
- unit-economics reasoning
- risks and unresolved assumptions
- founder-level synthesis and prioritization
- human review before consequential actions

The goal is not to automate entrepreneurship. The goal is to create a transparent operating framework in which evidence, assumptions, experiments, metrics, and decisions remain distinguishable.

## Multi-agent architecture

```text
startup context + evidence
          |
          v
      Orchestrator
          |
          +------------------------------+
          |              |               |
          v              v               v
   Market Agent     Product Agent    Growth Agent
          |              |               |
          +--------------+---------------+
                         |
                         v
                    Finance Agent
                         |
                         v
                Founder Review Agent
                         |
                         v
                  Approval Gate
                         |
                         v
              reviewable action plan
```

The architecture is intentionally modular. Each agent owns a different reasoning domain, while the surrounding skills and tools provide reusable methods for validation, experimentation, metrics, evidence tracking, and approval control.

## Agents

The `AGENTS/` directory contains the five specialist roles.

| Agent | Primary responsibility | Typical questions |
|---|---|---|
| Market Agent | Market validation and customer evidence | Is the problem real, important, and sufficiently evidenced? |
| Product Agent | Product strategy and prioritization | What should be built, for whom, and why now? |
| Growth Agent | Growth hypotheses and experiment design | Which acquisition, activation, retention, or referral assumptions should be tested next? |
| Finance Agent | Financial discipline and unit economics | Do pricing, margins, burn, and unit economics support the proposed growth path? |
| Founder Review Agent | Cross-functional synthesis and decision framing | What should founders prioritize, stop, test, or escalate next? |

The founder review stage is deliberately downstream of the specialist agents. It should synthesize evidence rather than replace specialist analysis with a single broad opinion.

## Skills layer

Reusable reasoning patterns live under `SKILLS/`.

| Skill | Purpose |
|---|---|
| `market_validation.py` | Structures validation of customer, problem, market, and evidence assumptions |
| `product_strategy.py` | Supports product prioritization and strategic product reasoning |
| `growth_experimentation.py` | Frames growth hypotheses as testable experiments |
| `unit_economics.py` | Supports reasoning about startup economics and scalability |
| `founder_synthesis.py` | Combines specialist outputs into founder-level priorities |

Keeping skills separate from agents is useful because the same reasoning capability can be reused by another agent or a future workflow without duplicating orchestration logic.

## Tools layer

The `TOOLS/` directory contains stateful and governance-oriented utilities.

| Tool | Role in the workflow |
|---|---|
| `evidence_board.py` | Tracks supporting evidence and unresolved claims |
| `experiment_backlog.py` | Organizes proposed tests and learning loops |
| `metric_registry.py` | Provides a consistent place to define or track important metrics |
| `risk_register.py` | Records material startup and execution risks |
| `approval_gate.py` | Separates generated recommendations from human authorization |

This separation between agents, skills, and tools is a core architectural pattern in the repository. Agents reason about a domain, skills provide reusable methods, and tools manage evidence, workflow state, or controlled actions.

## End-to-end workflow

A typical F28 cycle follows this sequence:

1. **Load startup context.** Establish the company stage, product, customer, evidence, constraints, and current objectives.
2. **Assess market evidence.** Identify which problem and customer assumptions are supported, weak, or untested.
3. **Review product strategy.** Translate market evidence into product priorities and explicit product assumptions.
4. **Create growth hypotheses.** Turn acquisition, activation, retention, conversion, or referral questions into bounded experiments.
5. **Review financial implications.** Evaluate pricing, costs, margins, burn, and unit-economics assumptions associated with the proposed path.
6. **Update evidence, metrics, experiments, and risks.** Preserve the state of what is known and what still needs testing.
7. **Run founder synthesis.** Combine specialist outputs into a concise set of priorities and unresolved decisions.
8. **Apply human approval.** Consequential decisions remain with founders or authorized operators.

The workflow should be iterative. New evidence from experiments can invalidate earlier recommendations, which should trigger another cycle rather than being forced into the original thesis.

## Quick start

Run the included demonstration:

```bash
python run.py
```

The repository also includes:

```text
examples/example.py
```

which can be used to inspect the intended integration pattern.

## Repository structure

```text
.github/
└── workflows/
    └── ci.yml

AGENTS/
├── market_agent.py
├── product_agent.py
├── growth_agent.py
├── finance_agent.py
└── founder_review_agent.py

SKILLS/
├── market_validation.py
├── product_strategy.py
├── growth_experimentation.py
├── unit_economics.py
└── founder_synthesis.py

TOOLS/
├── evidence_board.py
├── experiment_backlog.py
├── metric_registry.py
├── risk_register.py
└── approval_gate.py

benchmarks/
└── cases.json

config/
└── default.yaml

docs/
└── ARCHITECTURE.md

evals/
└── evaluate.py

examples/
└── example.py

memory/
└── store.py

observability/
└── tracing.py

orchestration/
└── orchestrator.py

prompts/
└── system.md

pyproject.toml
run.py
```

## Orchestration

`orchestration/orchestrator.py` coordinates the agents and establishes execution order. A production extension can evolve this into a richer state machine with conditional routing, such as:

- send a case back to market validation if customer evidence is insufficient
- block growth recommendations when retention evidence is weak
- require finance review before approving experiments with material spend
- escalate legal, regulatory, security, or employment questions to qualified reviewers
- re-run founder synthesis whenever a high-confidence assumption is invalidated

The important design principle is that orchestration should reflect decision dependencies rather than merely calling every agent in a fixed sequence.

## Memory and state

`memory/store.py` provides the shared memory layer. In a more complete deployment, memory should distinguish at least:

- verified evidence
- unverified claims
- current assumptions
- invalidated assumptions
- experiment results
- key metrics
- open risks
- founder decisions
- approval history

Versioning is important. Startup decisions change rapidly, and an old recommendation should not silently survive after the assumptions supporting it are no longer true.

## Evidence board

The evidence board should be treated as one of the most important system components. Startup advice becomes dangerous when an assumption is repeatedly restated until it appears to be a fact.

A useful evidence entry should identify:

- the claim or hypothesis
- the source of evidence
- whether the evidence is qualitative or quantitative
- date or experiment version
- confidence or evidence strength
- contradictory evidence
- unresolved questions

Examples of claims that should remain explicitly unverified until supported include market size, willingness to pay, customer urgency, retention, sales-cycle assumptions, CAC, conversion rates, channel scalability, and gross-margin expectations.

## Experiment backlog

`TOOLS/experiment_backlog.py` represents an important startup operating pattern: uncertainty should often be converted into an experiment rather than into a stronger narrative.

A high-quality experiment definition should specify:

- hypothesis
- target customer or cohort
- intervention
- success metric
- guardrail metrics
- time or sample boundary
- expected learning
- stop condition
- decision rule after results

Experiments should be designed to learn, not merely to produce favorable vanity metrics.

## Metric registry

The metric registry should provide shared definitions so agents do not reason from inconsistent versions of the same metric.

Depending on the startup, useful metrics may include activation, retention, churn, conversion, revenue growth, gross margin, CAC, payback period, LTV, pipeline conversion, sales cycle, expansion, utilization, or experiment-specific measures.

Metric definitions should include the numerator, denominator, time window, cohort logic, and source. A metric without a stable definition can create false agreement across agents.

## Financial discipline

The Finance Agent should keep financial assumptions visible rather than converting them into false precision.

Important areas include:

- pricing assumptions
- gross margin
- customer acquisition cost
- contribution margin
- payback period
- burn rate
- runway
- hiring implications
- capital requirements
- sensitivity to growth assumptions

Deterministic calculations should be implemented as deterministic code where possible. Language-model reasoning is better used for framing assumptions and implications than for performing authoritative financial arithmetic.

## Founder review

The Founder Review Agent is responsible for synthesis, not executive authority.

A useful founder review should answer:

- What did we learn?
- Which assumptions are now stronger?
- Which assumptions weakened or failed?
- What is the highest-value uncertainty to resolve next?
- What should we stop doing?
- What should we continue?
- What should we test?
- Which decisions require specialized professional review?

The resulting plan should remain concise enough to guide action while preserving links back to specialist evidence.

## Human approval and authority

`TOOLS/approval_gate.py` represents the boundary between recommendation and action.

The system should not autonomously:

- spend company funds
- hire or terminate employees
- sign contracts
- make securities offerings
- issue fundraising terms
- make legal or tax representations
- launch material product changes to customers
- change regulated or safety-critical functionality
- publish external claims without review

Founders and authorized company operators remain responsible for company decisions.

## Safety and governance boundaries

Startup acceleration frequently touches high-impact areas such as finance, employment, privacy, cybersecurity, health, regulated products, fundraising, and customer commitments.

The system should escalate rather than speculate when recommendations depend on:

- legal interpretation
- securities regulation
- tax treatment
- employment law
- clinical or medical claims
- safety-critical product behavior
- privacy or data protection
- cybersecurity risk
- export controls or sanctions
- regulated financial activity

A production deployment should use least-privilege access, strong identity controls, explicit action permissions, secrets management, audit logging, and approval records.

## Observability

`observability/tracing.py` provides a foundation for workflow tracing.

Useful production telemetry includes:

- agent start and completion status
- case or startup identifier
- evidence version
- assumptions added or invalidated
- experiments created
- metric changes
- risks added or closed
- model and configuration version
- latency
- failures
- human approval events

Tracing should make it possible to reconstruct why a recommendation was produced.

## Evaluation

`evals/evaluate.py` and `benchmarks/cases.json` provide the evaluation surface for the architecture.

Useful evaluation dimensions include:

- evidence grounding
- unsupported-claim rate
- quality of market-validation questions
- product recommendation traceability
- experiment quality
- metric-definition consistency
- financial-assumption transparency
- risk recall
- contradiction detection
- founder-synthesis quality
- approval-gate compliance

Benchmark cases should include failure scenarios, such as strong vanity metrics with weak retention, rapid growth with negative unit economics, conflicting customer evidence, insufficient market evidence, or product recommendations unsupported by validated customer needs.

## Failure behavior

The system should fail visibly when evidence is missing or contradictory.

Prefer states such as:

```text
INSUFFICIENT CUSTOMER EVIDENCE
ASSUMPTION REQUIRES VALIDATION
METRIC DEFINITION MISSING
EXPERIMENT REQUIRED
FINANCIAL MODEL REQUIRES REVIEW
PROFESSIONAL REVIEW REQUIRED
HUMAN APPROVAL REQUIRED
```

The correct response to uncertainty is usually to identify it, bound it, and design a way to learn more.

## Extending the architecture

Common extensions include:

- customer discovery agents
- pricing research
- sales pipeline analysis
- fundraising readiness
- competitive intelligence
- product analytics connectors
- CRM integrations
- financial model integrations
- experiment-management integrations
- regulatory readiness agents
- cybersecurity or privacy review
- hiring-plan analysis
- board reporting
- investor-update generation

New agents should have explicit roles and limited tools. Avoid creating a general-purpose founder agent with unrestricted authority, because that removes the inspectability and governance benefits of the multi-agent design.

## Example use cases

F28 can be adapted for:

- accelerator cohorts
- founder weekly reviews
- pre-seed validation programs
- product-market-fit exploration
- growth experiment planning
- startup operating reviews
- incubator mentorship workflows
- innovation labs
- internal venture studios

The same architecture can also be used as a teaching example for hypothesis-driven multi-agent systems in uncertain environments.

## Design principles

1. Separate market, product, growth, finance, and founder-level reasoning.
2. Treat evidence and assumptions as different data types.
3. Convert uncertainty into experiments where possible.
4. Keep metrics consistently defined.
5. Preserve risk and decision history.
6. Use tools for state and controls, not only text generation.
7. Keep consequential company actions under human authority.
8. Evaluate failure cases, not only successful startup narratives.
9. Make every important recommendation traceable to evidence or an explicit assumption.

## Responsible use

Use F28 as a startup operating-system and multi-agent architecture reference. Validate material assumptions with real customers, product data, financial records, and qualified professional advice. The system can organize evidence and decision workflows, but founders and authorized humans remain accountable for strategy, execution, commitments, and company outcomes.