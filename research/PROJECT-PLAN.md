# Sensory Dynamics

**Dissertation working title**

Identifying Neural Responses to Sensory Perturbations

**Research question**

Under what stimulus, context, and recording conditions can a perturbation-evoked EEG response be estimated reliably, and which components vary systematically with cognitive status?

**Working hypothesis**

Explicit modeling of sensory inputs, stimulus history, and acquisition uncertainty will produce response estimates that reproduce across recordings and improve interpretation of cohort differences. Each estimate carries its own uncertainty and applies to the experimental contrast that produced it.

## Engineering scope

Let $u_0(t)$ denote a reference stimulus and let $u_p(t)=P_p[u_0](t)$ denote a perturbation. $P_p$ may change intensity, timing, frequency content, or stimulus identity, or omit a scheduled event. Let $y(t)$ be the measured EEG vector, $c$ describe the context and recent stimulus history, and $\tau$ denote time relative to the event. The initial target is

$$
\Delta_p(\tau,c)=\mathbb{E}[y(\tau)\mid P_p,c]-\mathbb{E}[y(\tau)\mid P_0,c].
$$

A causal interpretation depends on experimental control and comparability. An ERP difference is the baseline estimate. Regularized lagged models can separate overlapping contributions when the event design supports that separation. Periodic inputs call for stimulus-frequency and harmonic estimates, subject to frequency order, artifacts, and recording resolution.

The dissertation can stand on three ECE contributions.

1. **Measurement and synchronization.** Estimate the timing and signal-quality requirements for reproducible stimulus-to-EEG measurement.
2. **System identification.** Develop and benchmark estimators for changes in response over time, across sensors, or at frequencies driven by the input.
3. **Reliability and transfer.** Quantify sensitivity to event jitter, signal loss, montage, participant variation, and protocol differences.

Physiology and measurement literature guide the choice and interpretation of signals. The first outcome is a reproducible sensor-level measurement. Stronger anatomical claims would require an appropriate forward model, sensor locations, and independent validation. The initial plan uses EEG recordings and a laptop.

## Phases and decision gates

### 0. Build and verify the research harness

- **When.** First week, with a working synthetic version already included.
- **Work.** Record stimulus and EEG clocks, event labels, timestamps and sampling rate in a documented schema. Inject a known response into synthetic data and recover it, then vary timestamp errors, responses, and noise to find failure cases.
- **Output and gate.** The current synthetic experiment recovers an injected 160 ms response at 156 ms. The next check is to measure response error as increasing jitter blurs the time-locked waveform. Carry a known-signal test into every real-data preprocessing change.

### 1. Reproduce a published auditory EEG contrast

- **Status.** The first archival waveform and reproducible source manifest are available. Cohort validation remains a separate phase. [Experiment record](experiments/EXP-002-ERP-CORE.md)
- **Work.** Load one ERP CORE auditory record and verify event counts, ordering, channel metadata, and reference. Plot frequent and rare tone averages and their difference, then measure uncertainty and replicate the procedure across participants. Use the published analysis as a benchmark and record any deviations. [ERP CORE](https://nemar.org/dataset/nm000132) · [MMN task details](https://www.hedtags.org/hed-task/papers/kappenman_2021_erp_core.html)
- **Output and gate.** A reproducible cohort figure and a benchmark for participant-level estimation. Investigate event mapping, references, filters, and trial counts before continuing if it diverges materially from the reference. Interpret the recovered effect as the combined intensity and probability contrast of that dataset.

### 2. Compare estimators and measure when each one fails

- **When.** First year, after the benchmark is reproducible.
- **Work.** Compare condition averages with deconvolution or regularized temporal response models using actual input features, timing, and recent stimulus history. Evaluate peak or window uncertainty, response stability, and effects of lower sampling rate, fewer trials, fewer channels, and label jitter. Use held-out participants for population claims and held-out blocks for within-person reliability where available. Learn normalization, feature selection, and model parameters inside the appropriate training split. [mTRF methods](https://doi.org/10.3389/fnhum.2016.00604)
- **Output and gate.** One versioned pipeline and a quantified performance envelope. Keep condition averages wherever the more complex model adds little reliability. When covariates are collinear, report the estimable contrast and specify the design that would resolve it.

### 3. Test clinically relevant contrasts using archives

- **When.** Years one to two, after verifying access, labels, and provenance.
- **Work.** Start with photic stimulation in OpenNeuro ds006036, estimating stimulus-frequency and harmonic responses within its protocol. Compare older control, Alzheimer’s, and frontotemporal dementia groups where age, recording quality, and metadata support it. Use the olfactory archive as a separate feasibility branch for an event-locked contrast. Check trial counts and data structure before planning group inference. [Visual EEG archive](https://doi.org/10.18112/openneuro.ds006036.v1.0.6) · [Olfactory EEG archive](https://doi.org/10.17632/sgzbgwjfkr.1)
- **Output and gate.** Cohort-specific effect estimates with confidence intervals and sensitivity analyses. Interpret frequency order and eye-state effects in the visual archive, and the bundled odor identity and probability contrast in the olfactory archive. Generalize the estimation procedure across datasets only where the validations support it. Keep cohort-specific estimates attached to their recording protocols.

### 4. Build a portable, time-verified acquisition prototype

- **When.** Bench development can begin alongside the archives. Budget one to two focused days plus several repeat sessions, or about one to two weeks around work, after hardware is available.
- **Work.** Drive an audio output from a timestamped stimulus manifest. Capture actual stimulus onset with a bench loopback, quantify offset and jitter, test dropped event handling, and export a standard event file. Develop measures for contact quality, artifacts, and retained trials. Bench measurement precedes any human research protocol. [LSL timing study](https://pubmed.ncbi.nlm.nih.gov/40959706/) · [UF participant research guidance](https://irb.ufl.edu/)
- **Output and gate.** A repeatable portable recording stack with timing and quality reports. Hardware and software acceptance thresholds follow the robustness analysis in phase 2. The stack remains useful with archival data even if prospective recruitment is postponed.

### 5. Test one question that the archives leave unresolved

- **When.** Years two to three if the advisor, UF review, budget, and recruitment path support it.
- **Work.** Choose the highest-value contrast after the archive results. One candidate is a physically identical auditory event presented in contexts with different histories to evaluate context sensitivity separately from physical differences. A visual or olfactory branch is available when it addresses a better-supported question. Specify the hypotheses, quality thresholds, exclusion rules, and primary summaries before collection. Size any pilot for technical feasibility and variance estimation, then use the resulting precision to plan a group study.
- **Output and gate.** A preregistered validation protocol and a feasibility report. A patient study additionally needs a recruitment and consent pathway, including appropriate assessment of capacity. If prospective collection remains infeasible, pursue validation on a second independent archive that measures the relevant contrast.

### 6. Integrate, validate, and write

- **When.** Years three to four, with manuscript drafts and code releases starting earlier.
- **Work.** Hold the final analysis fixed for an independent dataset or approved replication. Establish which results reproduce, and which vary with stimulus, montage, or cohort. Preserve reusable event tooling, estimators, validation code, and documentation as the dissertation software.
- **Output and gate.** A methods contribution, an archival application, and a validation contribution. A grant or product follow-up could develop the timing and signal-quality toolkit into a research workflow. A diagnostic use would require a separate clinical development and validation program.

## What each result unlocks

| Finding | What to test next | What can be reused |
| --- | --- | --- |
| A response shifts or shrinks when timestamps are perturbed | Measure actual stimulus onset, then rerun the latency and amplitude estimates | Timing calibration and simulators |
| Frequent and rare stimuli separate, with ambiguity about physical input or context | Match the physical input and vary recent history or stimulus probability | Stimulus specification, event schema, lagged model |
| An effect disappears with fewer sensors or more artifacts | Find the minimum sensor montage and number of clean trials for a prespecified precision | Channel-selection and signal-quality checks |
| Alzheimer’s and control estimates differ within a protocol | Check age, hearing or vision where measured, medication where available, artifact retention, and replication | Participant-level validation and sensitivity analyses |
| An effect differs across modalities | Test whether onset definition, stimulus design, or measured response explains the discrepancy | Shared reporting interface with modality-specific estimators |
| A response estimate replicates across independent samples | Define the smallest standardized assay that reproduces the estimate and the population for which it has evidence | Feasibility package for an advisor or a research-tool grant |

The pieces connect through a common record of **input and perturbation → measured event time → EEG samples → response estimate → uncertainty → supported conclusion**. An experiment can add a modality, a sensing device, or a cohort by retaining that record and declaring its own quality and analysis checks.

## Equipment and approval

### Minimum costs

Planning amounts in USD assume an existing laptop and headphones, unpaid investigator time, and no new participant or clinical expenses. Hardware figures use listed prices before taxes and shipping.

| Setup | Approximate incremental cost | Purpose |
| --- | ---: | --- |
| Existing datasets and synthetic inputs | $0 | Establish the first analysis and validate the pipeline. |
| A borrowed EEG system, if available | $0–50 in basic consumables | Verify electrode contact, timing, and repeatability with the actual system. |
| A fixed-montage Muse 2 | $250 | Check acquisition and data streaming. The fixed sites limit which research contrasts it can measure. [Muse 2](https://choosemuse.com/products/muse-2) · [BrainFlow channel locations](https://brainflow.readthedocs.io/en/stable/SupportedBoards.html#muse-2) |
| An OpenBCI Ganglion, dongle, cup electrodes, and paste | About $715 in listed parts, or $725–800 budgeted | Check a configurable four-channel montage and external event alignment. [Board](https://shop.openbci.com/products/ganglion-board) · [Dongle](https://shop.openbci.com/products/ganglion-dongle) · [Electrodes](https://shop.openbci.com/products/openbci-gold-cup-electrodes) · [Paste](https://shop.openbci.com/collections/frontpage/products/ten20-conductive-paste-8oz-jar) |

Obtain a loan or quote for a research-grade cap only when a specific experiment requires it. Pilot costs after that depend on channel count, equipment access, staff time, compensation, and approved procedures.

### UF human research review

Software development, synthetic signals, and electronic or acoustic bench testing precede any prospective human recording. UF determines the review requirements for formal secondary research and self-recording based on the proposed activity and data use. Student projects involving human participants require a UF faculty mentor under UF guidance. Protocol review and recruitment are separate from engineering setup. [UF non-human research guidance](https://irb.ufl.edu/wp-content/uploads/Guideline_Non-Human_Research.pdf) · [myIRB](https://my.irb.ufl.edu/) · [UF research roles](https://irb.ufl.edu/wp-content/uploads/Approved-Human-Research-Roles-Final.pdf)

### Project ownership

A qualified UF ECE faculty advisor would oversee measurement, estimator validation, and dissertation milestones. The first study uses public data and software. The prospective study depends on equipment access, a recruitment plan, and the applicable UF approvals. [ECE Ph.D. committee requirements](https://ece.ufl.edu/academics/graduate/degree-programs/phd/)
