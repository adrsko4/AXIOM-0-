# Trust and security boundaries

The initial implementation would run on authorized NVIDIA GPU systems. Host or driver compromise, arbitrary telemetry fabrication, collusion and remote delegation may invalidate observed results. Identical observable transcript distributions under two hypotheses imply no distinguishing advantage at equal priors; even multiple correlated features do not remove this limitation.

| Threat | Research response | Residual risk |
|---|---|---|
| Misreported model / restricted resource | compare controlled reference profiles | unknown configurations, delegation |
| Legitimate power or thermal throttling | conditional model and abstention | regime coverage |
| Replay or synthetic telemetry | fresh challenge seeds and controlled test fixtures | untrusted origin, relay |
| Co-tenancy interference | reserve heavy tests, consent for light probes | shared sensors and resources |
| Model poisoning | curated provenance, locked train/test split | biased reference sample |
| Identifier privacy | pseudonymous group IDs, data minimization | linkage through rare configurations |

No certified device identity, trusted measurement, non-repudiation, confidential computation, secure remote workload execution, blockchain verification or fraud-proof system is delivered in this phase. Future hardware evidence will be evaluated separately. A public benchmark score must never be sold as a cryptographic certificate.
