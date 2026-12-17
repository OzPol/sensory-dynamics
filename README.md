# Sensory Dynamics

Reproducible analysis of how controlled changes in sensory input affect recorded neural responses. The project publishes a synthetic validation benchmark and a descriptive auditory response from ERP CORE.

[Project site](https://ozpol.github.io/sensory-dynamics/) · [Software documentation](docs/REPRODUCIBILITY.md) · [Public datasets](research/DATASETS.md)

## Run the first experiment

Install [Python 3.14](https://www.python.org/downloads/) and run from the repository root. The demo uses the standard library and runs directly from the checkout.

```sh
make test
make demo
```

`make demo` writes a synthetic reference waveform, perturbation waveform, and difference waveform to `runs/synthetic/waveforms.csv`. The accompanying `summary.json` includes the seed, injected parameters, and recovered peak. To run directly, use this command. On Windows, use `py -3.14` in place of `python3.14`.

```sh
python3.14 -m sensory_dynamics.demo --config configs/synthetic.toml --output runs/synthetic
```

### Docker

```sh
docker build -t sensory-dynamics .
mkdir -p runs
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD/runs:/app/runs" sensory-dynamics
```

Both paths use Python 3.14. CI reads the version from `.python-version` and runs the unit tests, command-line experiment, and Docker smoke test.

## Research

| Start here | Purpose |
| --- | --- |
| [Project plan](research/PROJECT-PLAN.md) | Phases, decision gates, cost, and UF approvals |
| [Roadmap](research/ROADMAP.md) | The current research queue |
| [Atlas](research/ATLAS.md) | Questions, experimental contrasts, and follow-up branches |
| [Datasets](research/DATASETS.md) | Sources, access, and supported comparisons |
| [Reading log](research/READING-LOG.md) | What each paper supports and how it informs the work |
| [Experiments](research/experiments/) | Experiment designs and analysis records |

The [ERP CORE experiment](research/experiments/EXP-002-ERP-CORE.md) documents the Fz contrast for one public recording. The synthetic and ERP CORE waveforms are published in `site/data/` with CSV exports and run summaries. Versioned source archives retain the complete releases. Downloaded inputs belong in the ignored `data/` directory and analysis outputs belong in `runs/`.

## Manuscript and site

- **Overleaf.** Run `make overleaf` and import `dist/sensory-dynamics-overleaf.zip` with **New Project → Upload Project**. Git is the source of truth. Bring manuscript edits back through a pull request. Run `make manuscript` for a local PDF with LaTeX installed. [Overleaf project upload](https://docs.overleaf.com/managing-projects-and-files/uploading-a-project)
- **Project site.** Preview with `python3.14 -m http.server 8000 --directory site`. The Pages workflow publishes `site/` from the repository's default branch when GitHub Actions is selected as the publishing source. Pull-request builds package the static preview as an Actions artifact. [GitHub Pages publishing](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
- **Agent instructions.** [AGENTS.md](AGENTS.md) anchors project context. The [research review agent](.github/agents/research-review.agent.md) checks claims, provenance, and evaluation design.
