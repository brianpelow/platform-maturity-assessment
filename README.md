# platform-maturity-assessment

> Interactive platform maturity assessment for engineering leaders. Six domains, twenty-six questions, scored report with prioritized recommendations and reference implementations.

## Try it

**[brianpelow.github.io/platform-maturity-assessment](https://brianpelow.github.io/platform-maturity-assessment/)**

## What it covers

Six domains across 26 questions:

| Domain | What it measures |
|--------|-----------------|
| Delivery | Deployment frequency, pipeline automation, change failure rate |
| Reliability | SLOs, MTTR, incident response, error budgets |
| Security | Policy-as-code, compliance automation, audit trail generation, agent identity, least agency |
| Dev Experience | Scaffolding speed, service catalog, PR automation, toil ratio |
| Observability | Correlated telemetry, root cause speed, tech debt tracking |
| Governance | AI decision records, model registry, verified authority, agent tracing, automated evidence |

## How it works

Each question is scored 1-5 via slider. The assessment produces:

- An overall maturity score (1.0-5.0) mapped to Initial/Managed/Defined/Measured/Optimizing
- A radar chart across all six domains
- Up to 6 prioritized recommendations with links to reference implementations
- Links to the strategy documents and CTO interview simulator

## Reference implementations

Every recommendation links to a working repo that implements the solution:

- [image-governance-pipeline](https://github.com/brianpelow/image-governance-pipeline) -- policy-as-code, deployment gates
- [cab-automation](https://github.com/brianpelow/cab-automation) -- CAB risk scoring, audit trail
- [IncidentPilot](https://github.com/brianpelow/IncidentPilot) -- automated incident response
- [PlatformSLOBoard](https://github.com/brianpelow/PlatformSLOBoard) -- SLO tracking, error budgets
- [ai-governance-framework](https://github.com/brianpelow/ai-governance-framework) -- replay imperative
- [platform-maturity-model](https://github.com/brianpelow/platform-maturity-model) -- 5-level framework
- [compliance-chaos-engineer](https://github.com/brianpelow/compliance-chaos-engineer) -- tests whether controls catch unverified agent authority

## License

Apache 2.0