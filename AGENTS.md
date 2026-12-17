# Project instructions

- Read `research/PROJECT-PLAN.md` and `research/ROADMAP.md` before modifying the research design. Read the relevant experiment card before running or changing an analysis.
- Keep scientific claims tied to a dataset version, participant split, preprocessing configuration, and figure or metric. State what was measured, what was inferred, and relevant alternative explanations.
- Update the experiment card with the command, configuration, output location, and decision when a result changes the plan. Mark proposed, synthetic, and observed results explicitly.
- Store raw signal recordings and identifiable participant information in authorized storage. Repository and site data consist of documented public metadata and licensed derivatives with source attribution.
- Use the Python version in `.python-version`. Run `make test` and `make demo` after code changes. Use synthetic inputs in CI.
- Work on a separate branch with hyphens as separators. Submit changes to the default branch through a pull request.
- Review every file added to `site/` for publication. Treat Git as the manuscript source of truth.
