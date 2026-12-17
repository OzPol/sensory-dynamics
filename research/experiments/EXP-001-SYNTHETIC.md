# EXP-001 — Recover a known time-locked response

- **Status** Verified with synthetic data.
- **Question** Can epoching, baseline correction, and averaging recover an injected condition difference?
- **Inputs** Deterministic synthetic trace with sample-indexed events, 60 trials per condition, 250 Hz, and a −3 µV Gaussian centered at 160 ms in the perturbation trials.
- **Command** `python3.14 -m sensory_dynamics.demo --config configs/synthetic.toml --output runs/synthetic`
- **Artifacts** `runs/synthetic/waveforms.csv` and `runs/synthetic/summary.json`.
- **Acceptance criteria** Recover the expected polarity, latency within 40 ms, and magnitude greater than 1 µV. Verify baseline behavior and repeatable file outputs in tests.
- **Result** −3.455 µV at 156 ms using the committed configuration.
- **Next action** Use an external event map and fixture to reproduce the ERP CORE benchmark. For simulations, quantify performance under event jitter and fewer clean trials.
