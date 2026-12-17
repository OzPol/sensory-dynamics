# Roadmap

## Current milestone

Extend the [single-recording ERP CORE benchmark](experiments/EXP-002-ERP-CORE.md) to a cohort analysis with declared preprocessing and participant-level uncertainty.

- [x] Establish a reproducible environment and deterministic synthetic positive control.
- [x] Pin the ERP CORE release and the first complete subject's inputs by SHA-256.
- [x] Export the synthetic and single-recording EEG waveforms, trial counts, and run summaries.
- [ ] Compare preprocessing and response estimates against the published ERP CORE reference analysis.
- [ ] Repeat on the cohort and summarize participant-level stability.

## Next dependencies

| Milestone | Prerequisite |
| --- | --- |
| Compare lagged estimators and condition averages | A reproducible ERP benchmark |
| Estimate responses in the visual and olfactory archives | Documented protocol and cohort metadata |
| Measure timing and repeatability of a portable prototype | Bench equipment or a suitable system on loan |
| Select a prospective experiment | A specific open contrast, a UF advisor, and the applicable approvals |
| Prepare the first public result | Reviewed figures and sharing terms for inputs and derivatives |

Use the [project plan](PROJECT-PLAN.md) for phase decisions and the [atlas](ATLAS.md) for alternative questions when the data change the plan.
