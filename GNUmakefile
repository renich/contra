SHELL := /usr/bin/bash
.SHELLFLAGS := -euo pipefail -c
.DEFAULT_GOAL := all

RST_FILES := $(shell find . -name "*.rst" -not -path "*/.*")
BASH_SCRIPTS := $(wildcard scripts/*.bash)

.PHONY: all
all: check

.PHONY: check
check: check-rst check-slashes check-bash

.PHONY: check-rst
check-rst:
	rstcheck $(RST_FILES)

.PHONY: check-slashes
check-slashes:
	@echo "Checking for illegal spaces around forward slashes in RST..."
	@! grep -rn " / " --include="*.rst" . || (echo "Error: Found spaces around forward slashes!" >&2 && exit 1)
	@echo "Formatting clean: zero spaces around slashes."

.PHONY: check-bash
check-bash:
	shellcheck $(BASH_SCRIPTS)

.PHONY: diagrams
diagrams:
	./scripts/build-diagrams.bash

.PHONY: clean
clean:
	rm -rf __pycache__ scripts/__pycache__ *~ .*.un~ prepared_drafts.json prepared_case_study_drafts.json
