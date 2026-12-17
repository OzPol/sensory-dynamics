# Research atlas

The organizing unit is a signal contrast with a defined input, context, measurement, and expected outcome. The same code can implement a comparison across datasets when their measurements support the same estimand.

| Contrast | Start with | Outcome | What might change the interpretation |
| --- | --- | --- | --- |
| Frequent versus rare tones | ERP CORE, auditory MMN task | Auditory difference waveform and latency stability | Tone intensity, recent history, and trial counts |
| The same event under two stimulus histories | Published paradigms, then a controlled prospective design if feasible | Context-sensitive change after controlling the physical input | Adaptation, attention, and learned regularity |
| Stimulus-frequency response under periodic visual input | OpenNeuro ds006036 | Power or phase consistency at the drive frequency and harmonics | Eye state, frequency order, or photic artifacts |
| Rare versus frequent odors | Sedghizadeh et al. archive | Event-locked difference and repeatability under sparse sampling | Fixed identity and probability, timing, age, and limited channels |
| Healthy aging versus a clinical group under one recording protocol | Visual or olfactory archive | Participant-level change with uncertainty | Cohort composition, sensory function, medication, and data quality |
| Performance under changes in recording quality | Synthetic, then event-marked data | Error as timing jitter, noise, or sensor loss increases | Changes in preprocessing, reference, and montage |
| Whether stability estimates transfer to epilepsy recordings | Optional TUH Seizure Corpus | Robustness around annotated states and artifacts | Clinical montage, dataset shift, and label definitions |

## Questions worth keeping open

- What distinguishes a lower-amplitude response from a normal response with greater latency variation across trials?
- Can a lagged model recover responsiveness to the same input under two histories when event responses overlap?
- How far can the montage be reduced before the estimate loses reliability at a defined precision?
- Is an apparent clinical group effect stable after restricting to matched recording and participant conditions?
- Which components of the analysis transfer across sensory modalities, and which require a different event or observation model?

Use the [reading log](READING-LOG.md) to attach evidence to each question and the [experiment cards](experiments/) to record each test. The optional epilepsy branch uses seizure annotations as state labels. A controlled sensory-response comparison would need an archive or new protocol with comparable stimuli and event timing. [TUH EEG Corpus](https://isip.piconepress.com/projects/nedc/html/tuh_eeg/)
