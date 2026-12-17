# Reading log

| Source | Relevant observation | Limits and next action | Status |
| --- | --- | --- | --- |
| Kappenman et al. (2021), ERP CORE | Publishes EEG, paradigms, and a benchmark analysis for seven ERP components | Recover the auditory stimulus contrast, then inspect reference and filter choices. Use its documented physical and probability manipulation when interpreting the result. [Paper](https://doi.org/10.1016/j.neuroimage.2020.117465) | Source identified |
| Crosse et al. (2016), multivariate temporal response functions | Introduces lagged regression between continuous stimuli and neural signals | Implement a regularized comparator and test generalization with the stimulus and participant held out at the appropriate level. [Paper](https://doi.org/10.3389/fnhum.2016.00604) | Source identified |
| Kothe et al. (2025), Lab Streaming Layer | Describes clock synchronization and limits from acquisition latency | Measure actual stimulus onset and quantify the jitter the estimator can tolerate. [Paper](https://pubmed.ncbi.nlm.nih.gov/40959706/) | Source identified |
| Wacongne et al. (2011), auditory predictive hierarchy | Motivates using a controlled sequence design to study expected events | Treat it as an example of a control design. Choose perturbation parameters from the identification problem. [Paper](https://pubmed.ncbi.nlm.nih.gov/22147913/) | Source identified |
| Tarawneh et al. (2021), auditory evoked potentials in Alzheimer’s disease | Synthesizes evidence on auditory timing and amplitude changes in Alzheimer’s | Check how age, sensory function, and paradigm variation affect interpretation. [Paper](https://doi.org/10.3233/JAD-210556) | Source identified |
| OpenNeuro ds006036 and Sedghizadeh et al. (2023) | Provide distinct visual and olfactory recordings relevant to cognitive aging | Audit version, event files, available covariates, and valid subject splits before analysis. [Visual dataset](https://doi.org/10.18112/openneuro.ds006036.v1.0.6) · [Olfactory dataset](https://doi.org/10.17632/sgzbgwjfkr.1) | Sources identified |

Each entry records the supported claim, the relevant experiment or passage, the main limitation, and implications for the analysis.
