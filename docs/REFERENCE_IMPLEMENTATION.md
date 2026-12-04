# CPU-only reference scaffold

The Python 3.10+ standard-library implementation is a mathematical example, not the planned Rust/CUDA system. Run from repository root:

```sh
python -m unittest discover -s tests -v
python -m axiom_lab demo
python -m axiom_lab cluster-bound 20
```

Implemented: residual scoring with a supplied triangular factor, example decision policy, estimated probe-time planning (LIVE disabled), independent zero-event cluster bound, group split guard and descriptive metrics. No GPU runtime is invoked, no model is fitted, no device attestation or detection accuracy is demonstrated. All demo inputs are synthetic. The test suite checks reference behavior only; it is not scientific validation. Estimated scheduling cost is not application overhead. The group guard depends on correct group labels and cannot verify physical identities.

The Rust CLI in the specification remains a proposal. Future work: consent-aware CUDA and NVML adapters, output validation, dataset and model pipelines, independent device recruitment, and preregistered evaluation.
