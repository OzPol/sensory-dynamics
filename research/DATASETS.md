# Dataset inventory

| Dataset release | Signals and population | Repository assets |
| --- | --- | --- |
| **ERP CORE, NEMAR nm000132 v1.1.1** | Event-marked task EEG for 40 neurotypical adults | [Auditory waveforms](../site/data/erp-core-mmn/waveforms.csv), [event table](../site/data/source/erp-core-sub-001-events.tsv), [checksummed EEG inputs](../site/data/source/erp-core-inputs.json). [Full release](https://nemar.org/dataset/nm000132?v=v1.1.1) |
| **OpenNeuro ds006036 v1.0.6** | Visual photostimulation EEG for 36 Alzheimer’s, 23 frontotemporal dementia, and 29 control participants | [Event table excerpt](../site/data/source/ds006036-sub-001-events.tsv). CC0. [Full release](https://doi.org/10.18112/openneuro.ds006036.v1.0.6) |
| **OpenNeuro ds004504 v1.0.8** | Eyes-closed EEG from the corresponding groups | [Channel metadata excerpt](../site/data/source/ds004504-sub-001-channels.tsv). CC0. [Full release](https://doi.org/10.18112/openneuro.ds004504.v1.0.8) |
| **Mendeley olfactory EEG v1** | Four-channel event-marked EEG for 13 Alzheimer’s, 7 amnestic MCI, and 15 cognitively healthy older participants | [Dataset record](../site/data/source/olfactory-record.json). CC BY 4.0. [Full release](https://doi.org/10.17632/sgzbgwjfkr.1) |

## Provenance and attribution

- **ERP CORE.** Kappenman, Farrens, Zhang, Stewart, and Luck. The versioned NEMAR record lists CC BY 4.0. Its companion LICENSE specifies CC BY-SA 4.0. The redistributed event table and derived waveforms carry the companion license. The waveforms apply average reference, filtering, baseline correction, and averaging to the source recording. [Companion license](../site/data/source/erp-core-license.txt) · [Dataset DOI](https://doi.org/10.82901/nemar.nm000132)
- **Visual and resting EEG.** Ntetska et al. and Miltiadous et al. The example files are unmodified BIDS metadata from the tagged OpenNeuro snapshots. Pair linked photic and resting recordings by participant when constructing evaluation splits. [Photic descriptor](https://doi.org/10.3390/data10050064) · [Resting dataset](https://doi.org/10.18112/openneuro.ds004504.v1.0.8)
- **Olfactory EEG.** Sedghizadeh et al. The repository record identifies the version, channels, cohort counts, and source license. Frequent lemon and rare rose are a compound experimental contrast. [Data descriptor](https://doi.org/10.1016/j.dib.2023.109289) · [Dataset](https://doi.org/10.17632/sgzbgwjfkr.1)

The complete EEG releases are available from their versioned archives. The [reproduction instructions](../docs/REPRODUCIBILITY.md) include a checksum-verified download of the recording analyzed by the project. The TUH EEG Seizure Corpus is a separate registered-access resource for state estimation. [TUH EEG Corpus](https://isip.piconepress.com/projects/nedc/html/tuh_eeg/)
