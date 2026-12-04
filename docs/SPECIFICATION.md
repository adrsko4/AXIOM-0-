# AXIOM-0 v2.2 — draft research specification

Version: 2.2 | Status: design only | 2026-12-04

## Scope and rationale
Landauer's principle is a physical bound on erasure, not a hardware identifier. AXIOM-0 uses performance consistency as a statistical signal. A mathematically valid proof about fabricated measurements cannot authenticate their origin. No physical fingerprint alone establishes device identity or execution provenance.

## Reference architecture
| Layer | Purpose | Phase |
|---|---|---|
| L0 AMKE + ABPE | measurement and controlled probe budget | AXIOM-LAB |
| L1 N-APCP | nonlinear conditional anomaly score | AXIOM-LAB |
| L2 H-SVM | hierarchical statistical validation | AXIOM-LAB |
| L3 HTAL | distinct hardware assurance classes | future |
| L4 Workload Binding | authenticated device/session/job association | future |
| L5 ZK & Evidence | private verification and aggregation | future |
| L6 Economic Security | attributable violations and dispute resolution | future |
| L7 Router | customer policy, scheduling and service selection | future |

## L0: measurement engine (AMKE)
| Probe | Observable | Caveat |
|---|---|---|
| K1 integer | dependent arithmetic timing | microbenchmark, not proof of sequential work |
| K2 FMA | FP32/FP64 latency/throughput | precision and operation counts explicit |
| K3 tensor | matrix throughput | supported data types and shapes explicit |
| K4 cache | pointer-chasing timing | working set and access pattern explicit |
| K5 memory | effective GB/s | HBM or GDDR, not presumed full-device bandwidth |
| K6 thermal | power, energy, temperature, optional thermal decay | sensor resolution, cooling and idle baseline constrain inference |

Validate outputs; index threads globally; inspect compiled SASS; avoid shared output races. Record driver/compiler, launch geometry, clocks, elapsed time, probe hashes and quality flags. GPU cycle counts include scheduling effects. LCG recurrence is algebraically shortcuttable and unsuitable as proof of work. No microsecond thermal sampling is assumed. Use an optional first-order thermal model only when fit is justified: `tau = R_th C_th`; after a pulse, `T(t) = T_ambient + (T0-T_ambient) exp(-t/tau)` under constant ambient and negligible residual heating.

## ABPE: adaptive budgeted probe engine
GENESIS and PREFLIGHT permit heavy probes only in reserved, authorized windows. LIVE is disabled by default; only shortened K1/K2/K4 may be considered with explicit consent and measured resource budget. PASSIVE launches no kernels but telemetry reads can still have cost. MIG profiles describe the allocated instance, not entire GPU capability.

$$\sum_i a_i c_i \le \varepsilon W$$

Here W is the observation window, c_i estimated probe duration and a_i the selection indicator. Information/cost `ICR_i = I_i/(c_i+delta)` is a candidate heuristic, not a guarantee of additive information or application overhead. Use simple safe schedules first. Measure actual impact separately:

$$O_L=(L_{probe}-L_0)/L_0,\qquad O_T=1-Q_{probe}/Q_0.$$

A target below 0.5% for selected LIVE workloads is a research goal only. Stop or switch to passive on interference, uncertain resource isolation, errors or lack of consent.

## L1: nonlinear adaptive physical consistency (N-APCP)
Let x be standardized measurement features and z operating context (temperature, clock, power limit, utilization, memory clock, allocation profile). Fit a reference conditional on regime s, treating power/thermal limits as overlapping flags; fit interactions only when data support them. Hysteresis may be modelled by a pair of fitted thresholds and previous state; no universal thresholds are assumed.

$$\hat{x}_s(z)=\mu_s+\sum_j f_{sj}(z_j),\qquad r=x-\hat{x}_s(z).$$

Use regularized splines as a candidate, compare to linear and static baselines. With a positive definite regularized residual covariance:

$$Q_s=(\Sigma_s+\lambda I)^{-1}=L_s^T L_s,\qquad D_s^2=r^TQ_sr=\|L_sr\|_2^2.$$

L_s is the upper triangular factor. Compute it offline. Fit preprocessing, thresholds and covariance on training groups only. For missing mandatory features, use an explicitly validated subset model or abstain; do not silently substitute zero. No chi-square distribution is presumed. Decision states: PASS, RETEST, ANOMALY, INCONCLUSIVE. Anomaly is not fraud.

## L2: H-SVM
See [experimental protocol](EXPERIMENTS.md). Independent units must be justified; repeated runs do not create new devices. Final scores are out-of-group. Publish uncertainty, abstentions, negative findings and actual sample counts.

## Future scope — no grant deliverable
HTAL distinguishes Tier 1 (verified CPU/GPU protected execution path), Tier 2 (partial hardware evidence), Tier 3 (statistical performance only). Capability discovery is mandatory. Workload binding needs attested code and an authenticated session routing the actual workload. SPDM does not automatically sign arbitrary telemetry. ZK proves a specified relation, not provenance. Freshness uses explicit expiration and invalidation on changed session or configuration; any exponential decay is policy, not a probability of honesty. Economic penalties require attributable, objective violations; a statistical anomaly is insufficient. None of these layers is implemented or promised under the initial grant.
