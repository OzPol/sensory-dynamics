# Software and reproducibility

## Synthetic benchmark

The Python 3.14 standard-library runner generates paired waveforms from overlapping time-locked synthetic trials. It reports the injected parameters, the measured difference peak, and the per-sample amplitudes.

```sh
make test demo
```

The outputs appear in `runs/synthetic/`. The site release includes the same [waveforms](../site/data/synthetic/waveforms.csv) and [parameters](../site/data/synthetic/summary.json).

## ERP CORE auditory benchmark

The optional archival analysis uses MNE, NumPy, and SciPy. The requirements file pins Python 3.14 wheels and their SHA-256 hashes. The recorded run used CPython 3.14 on Linux.

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install --require-hashes --only-binary=:all: -r requirements-erp.txt
python3.14 scripts/fetch_erp_core.py
.venv/bin/python -m sensory_dynamics.erp_core --output runs/erp-core-mmn
```

The downloader verifies the three source files against a versioned [manifest](../site/data/source/erp-core-inputs.json). It stores approximately 84 MB in `data/erp-core/`. The [experiment record](../research/experiments/EXP-002-ERP-CORE.md) documents the analyzed events, preprocessing, interpretive limitations, and source credit.

## Interchange format

Each `waveforms.csv` has four columns, `time_s`, `reference_uv`, `perturbation_uv`, and `difference_uv`. The difference is perturbation minus reference. The run summary records source, filtering or simulation parameters, sample rate, trial counts, and measured peak.

## Website

```sh
python3.14 -m http.server 8000 --directory site
```

The static site loads traces directly from the tabular exports. Dataset excerpts retain their source terms and attribution in the [data inventory](../research/DATASETS.md).
