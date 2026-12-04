# CLI and data contract (proposed)

Planned platform: Linux, Rust CLI with CUDA/PTX kernels and NVML adapter; optional DCGM. Capability matrix must be determined experimentally. Commands below are interface examples and do not yet exist.

```sh
gpu-watch inventory --output inventory.json
gpu-watch run --mode preflight --plan plan.json --output run.jsonl
gpu-watch run --mode live --budget-pct 0.5 --output live.jsonl
gpu-watch validate --dataset data/ --split grouped --output report/
```

A record should include: schema_version, run_id, gpu_group_id, provider_group_id, session_id, workload_id, challenge_seed, timestamp, gpu_family, driver_version, cuda_version, kernel_hash, mode, mig_profile, feature_values, feature_units, context, source, quality_flags, label, label_provenance, elapsed_ms. Missing values are null with a reason. No raw device serial, credentials, wallet keys or customer content in the public dataset.

An illustrative fixture is provided in `examples/run.synthetic.json`. It is not measured data. Future schema changes require versioning. The manifest will record hashes, environment and preprocessing. A file hash proves file consistency, not measurement authenticity.

A draft structural JSON Schema is available at [schemas/run.schema.json](../schemas/run.schema.json). It does not validate scientific integrity, unit consistency, provenance or group identity. Those require separate checks.
