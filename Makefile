.PHONY: test demo overleaf manuscript

PYTHON ?= python3.14

test:
	$(PYTHON) -m unittest discover -s tests -v

demo:
	$(PYTHON) -m sensory_dynamics.demo --config configs/synthetic.toml --output runs/synthetic

overleaf:
	$(PYTHON) scripts/package_overleaf.py

manuscript:
	mkdir -p build/manuscript
	cd manuscript && latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=../build/manuscript main.tex
