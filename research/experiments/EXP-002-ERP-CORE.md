# EXP-002 — ERP CORE auditory benchmark

The single-recording analysis estimates the rare-minus-frequent EEG response at Fz for ERP CORE participant `sub-001` in release 1.1.1. The entire event table, waveforms, and run summary are available with the project. [Source release](https://nemar.org/dataset/nm000132?v=v1.1.1) · [ERP CORE article](https://doi.org/10.1016/j.neuroimage.2020.117465)

| Analysis item | Specification |
| --- | --- |
| Input | Continuous EEGLAB recording at 1,024 Hz with the BIDS event table |
| Conditions | Frequent 80 dB, code 80, and rare 70 dB, code 70 |
| Timing | Event onset in seconds mapped to the nearest recording sample |
| Preprocessing | Average EEG reference, 0.1–30 Hz FIR filtering at Fz, and −200 to 500 ms epochs with a pre-event baseline |
| Quality criterion | 150 µV peak-to-peak threshold at Fz |
| Outcome | Descriptive minimum of the rare-minus-frequent waveform from 100 to 250 ms |
| Result | −2.475 µV at 159.18 ms with 785 frequent and 200 rare trials retained |

Event code 180 is excluded from the contrast. The task changes intensity and probability together. This estimate characterizes the joint contrast in a single recording. Cohort inference requires participant-level analysis, preprocessing sensitivity checks, and comparison with the published benchmark.

- [Input checksum manifest](../../site/data/source/erp-core-inputs.json)
- [Original events](../../site/data/source/erp-core-sub-001-events.tsv)
- [Waveforms](../../site/data/erp-core-mmn/waveforms.csv)
- [Run summary](../../site/data/erp-core-mmn/summary.json)
- [Reproduction commands](../../docs/REPRODUCIBILITY.md)

The recording and event table originate from Emily S. Kappenman, Jaclyn L. Farrens, Wendy Zhang, Andrew X. Stewart, and Steven J. Luck. ERP CORE, version 1.1.1, NEMAR. The site waveforms are an adaptation produced by the analysis specified above. The accompanying source license applies to the event table and derived waveform files. [Source license](../../site/data/source/erp-core-license.txt) · [Dataset DOI](https://doi.org/10.82901/nemar.nm000132)
