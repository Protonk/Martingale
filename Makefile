# A command-line Sage installation, or the SageMath app on macOS.
SAGE ?= $(or $(shell command -v sage 2>/dev/null),$(lastword $(wildcard /Applications/SageMath-*.app/Contents/Frameworks/Sage.framework/Versions/Current/local/bin/sage)),sage)
PY = "$(SAGE)" -python
INDEX_PYTHON ?= $(or $(wildcard build/index-env/bin/python),python3)

# Confine default caches to this checkout. Respect existing overrides.
export DOT_SAGE ?= $(CURDIR)/build/sage
export MPLCONFIGDIR ?= $(CURDIR)/build/matplotlib
export TEXMFVAR ?= $(CURDIR)/build/texmf-var
TEXBIN = $(firstword $(dir $(wildcard .tools/TinyTeX/bin/*/xelatex)))
ifneq ($(TEXBIN),)
export PATH := $(CURDIR)/$(TEXBIN):$(PATH)
endif

export SECTION

.PHONY: check calculations proofs verify paper index check-index lean sources test

check:
	$(PY) experiments/turnpike.py $(if $(SECTION),--section "$${SECTION}")

calculations:
	@$(PY) experiments/turnpike.py --list

proofs:
	@python3 scripts/proofs.py $(if $(SECTION),--section "$${SECTION}")

verify:
	$(PY) scripts/sources.py
	$(PY) scripts/verify.py

paper:
	$(PY) scripts/edition.py
	$(MAKE) verify

index:
	$(PY) index/inspect_math.py
	STIX_DIR="$(or $(STIX_DIR),$$($(PY) -c 'from matplotlib import get_data_path; print(get_data_path()+"/fonts/ttf")'))" \
		"$(INDEX_PYTHON)" index/print_index.py
	python3 index/test_index.py

check-index:
	python3 index/verify_index.py
	python3 index/test_index.py
	$(PY) index/inspect_math.py

lean:
	./scripts/check-lean.sh

sources:
	$(PY) scripts/sources.py --fetch

test: override SECTION =
test: verify check-index check lean
