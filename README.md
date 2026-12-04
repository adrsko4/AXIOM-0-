# AXIOM-0 v2.2 | AXIOM-LAB

**Hybrid Adaptive Physical Consistency Zero-Knowledge Attestation (HAPC-ZKA)** — research specification for GPU performance verification in decentralized AI infrastructure.

> **Status: research specification with CPU-only reference scaffold.** This repository contains a research plan and executable mathematical examples, not a working GPU verifier. No GPU measurements, security guarantees, funded partnerships or production deployments are claimed. Zero-knowledge attestation is future work.

## Why AXIOM-LAB?
GPU rental customers need to distinguish declared device identity from observed service performance. Device identifiers and host telemetry can be falsified, while legitimate throttling and shared resources change performance. AXIOM-LAB studies whether multi-dimensional, context-aware profiling detects performance mismatches better than simple benchmarks, at a measured monitoring cost.

## First funded phase
| Layer | Component | Deliverable |
|---|---|---|
| L0 | AMKE / ABPE | Planned Rust CLI, GPU microbenchmarks, budgeted probing |
| L1 | N-APCP | Nonlinear physical-consistency model |
| L2 | H-SVM | Group-aware experimental validation |

**Genesis grant request:** USD 50,000 over 24 weeks, including a proposed USD 10,000 mobilization advance (USD 5,000 AI hardware, USD 3,000 eligible incorporation/operations, USD 2,000 gross founder support). Remaining USD 40,000 in milestone-linked funding, with stage advances or another approved cash-flow arrangement required before unfunded work. Optional compute credits separate. No award confirmed. See [grant proposal](grants/PROPOSAL.md), [milestones](grants/MILESTONES.md), [budget](grants/BUDGET.csv) and [two-award option](grants/COFUNDING.md). See also the [one-page application](grants/ONE_PAGE.md) and [cash-flow terms](grants/CASH_FLOW.md).

## Quick start (CPU only)

Requires Python 3.10+; no third-party packages or GPU needed.

```sh
python -m unittest discover -s tests -v
python -m axiom_lab demo
```

See [reference implementation](docs/REFERENCE_IMPLEMENTATION.md). All demo values are synthetic. The production-oriented Rust/CUDA CLI is not implemented.

## Read the documentation
- [Technical specification](docs/SPECIFICATION.md)
- [Experimental protocol](docs/EXPERIMENTS.md)
- [Threat model and trust boundaries](docs/SECURITY_MODEL.md)
- [CLI and data contract](docs/CLI_AND_DATA.md)
- [Roadmap and acceptance criteria](ROADMAP.md)
- [Research references](docs/REFERENCES.md)
- [Funding and co-funding policy](grants/FUNDING_POLICY.md)

## Contributing and license
Contributions and reproducibility feedback are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Original project materials are licensed under [Apache License 2.0](LICENSE), subject to the rights of their respective copyright holders. Third-party materials and future datasets may have separate terms. No affiliation with NVIDIA, Nosana, io.net, Solana or other vendors is implied.
