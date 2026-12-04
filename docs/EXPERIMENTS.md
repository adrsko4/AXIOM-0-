# AXIOM-LAB experimental protocol

## Hypotheses
- H1: multi-feature profiling reduces misclassification versus single benchmarks at matched operating points.
- H2: context-aware nonlinear models reduce false rejection compared with static and linear baselines at comparable FAR and coverage.
- H3: models generalize to held-out physical devices; provider-held-out performance is exploratory if sample size permits.
- H4: budgeted LIVE/passive monitoring has lower application interference than full probes while retaining useful detection for observable anomalies.

## Recruitment and design
Target 5–8 GPU families, 20–30 distinct confirmed physical devices, >10,000 measurement repetitions, conditional on access and budget. These are goals, not commitments or independent sample counts. Record provider/device/session groups, allocation, workload, consent, operating context and label provenance. Unknown physical identity must be conservatively grouped. Randomize probe order within blocks, use paired comparisons and record warm-up, cooldown and invalid runs.

Scenarios: ordinary workloads and legitimate throttling; controlled device/profile mismatch; resource restriction; synthetic altered telemetry; authorized replay or delegated response simulation. No testing of third-party resources without consent. Separate controlled mismatches from actual adversarial detection claims.

## Splits and inference
Use leave-one-device-out or grouped outer folds and grouped inner model selection. Keep the final test set untouched by threshold selection. Evaluate leave-one-provider-out only if enough independent providers. Avoid leakage from repeated sessions and identifiers. Publish counts by provider, physical GPU, configuration and repetition. Compare identical trial sets; report macro averages by GPU and scenario, and group-aware uncertainty when supported. With few independent groups, report descriptive results rather than precise population claims.

For equal cluster size m, K independent clusters and exchangeable intracluster correlation rho, planning approximation:

$$N_{eff}=\frac{Km}{1+(m-1)\rho},\qquad \lim_{m\to\infty}N_{eff}=K/\rho\quad(\rho>0).$$

This is not a valid substitution into an exact binomial confidence interval. For K independent, identically distributed cluster-level tests with zero clusters exhibiting any success, the exact one-sided 95% upper bound on **cluster event risk** is `1 - 0.05^(1/K)`. K=20 gives 13.91%; K=30 gives 9.50%. It is not per-attempt FAR.

## Metrics and baselines
Define the decision policy before evaluation. FAR = mismatched trials marked PASS / all labelled mismatched trials. FRR (anomaly rejection) = matched trials marked ANOMALY / all labelled matched trials. Also report operational non-admission rate among matched trials including RETEST and INCONCLUSIVE, plus coverage and all decision frequencies in both classes. Report before and after the allowed retest policy; never hide abstentions. Report ROC/PR where appropriate, P50/P95/P99 latency and actual application overhead. Compare basic inventory, single probe, static multivariate profile, linear conditional model and nonlinear conditional model on equivalent data and coverage.

For LIVE use randomized paired A/B or ABBA blocks, identical workload/settings and sufficient repetitions; distinguish noise from measured effect, report uncertainty. Report inference tail latency and training throughput separately where supported. Negative and inconclusive results are valid outcomes.
