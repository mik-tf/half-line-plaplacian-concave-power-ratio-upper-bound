PYTHON ?= python3
MDTEXPDF ?= mdtexpdf
PAPER_PDF := half-line-plaplacian-concave-power-ratio-upper-bound.pdf

.PHONY: all check figures pdf lean sums verify-sums clean

all: check figures pdf

check: results/verify_airy_and_power.txt results/boundary_scan.txt results/run_all.txt

results/run_all.txt: code/run_all.py code/verify_airy_and_power.py code/verify_boundary_scan.py code/common.py
	@mkdir -p results
	$(PYTHON) -B code/run_all.py > $@
	@tail -n 5 $@

figures:
	$(PYTHON) -B code/generate_figures.py

pdf: $(PAPER_PDF) intro/intro.pdf

$(PAPER_PDF): paper.md $(wildcard figures/*.png)
	$(MDTEXPDF) convert --read-metadata $< $@

intro/intro.pdf: intro/intro.md $(wildcard figures/*.png)
	cd intro && $(MDTEXPDF) convert --read-metadata intro.md intro.pdf

lean:
	cd lean && lake exe cache get && lake build && lake env lean AxiomsCheck.lean && lake env leanchecker HalfLineConcave.Basic

sums:
	find paper.md $(PAPER_PDF) intro code figures lean/HalfLineConcave lean/HalfLineConcave.lean lean/Challenge.lean lean/AxiomsCheck.lean lean/lakefile.lean lean/lean-toolchain lean/lake-manifest.json results -maxdepth 2 -type f ! -name SHA256SUMS ! -name '*.pyc' | LC_ALL=C sort | xargs sha256sum > results/SHA256SUMS

verify-sums:
	sha256sum -c --quiet results/SHA256SUMS

clean:
	rm -f $(PAPER_PDF) intro/intro.pdf
