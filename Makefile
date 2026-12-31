# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: MIT OR Apache-2.0
.PHONY: help check test publish-check install verify-install overview jpeg credits sizes measure

export PYTHONDONTWRITEBYTECODE := 1
PREFIX ?= /usr
DESTDIR ?=
SHARE = $(DESTDIR)$(PREFIX)/share

help: ## List the tasks
	@grep -hE '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-15s %s\n", $$1, $$2}'

check: ## The pictures, their sources and the pages
	@python3 scripts/check.py
	@python3 scripts/credits.py
	@python3 scripts/sizes.py
	@python3 scripts/check-readme.py
	@python3 scripts/check-name.py
	@python3 scripts/check_names.py
	@python3 -I scripts/check_links.py
	@python3 -I scripts/check_form.py
	@python3 -I scripts/check_snippets.py
	@python3 -I scripts/check_spelling.py
	@python3 -I scripts/check_complexity.py
	@python3 -I scripts/check_versions.py
	@python3 -I scripts/check_dependencies.py
	@python3 scripts/check-diagrams.py
	@bash -n PKGBUILD
	@echo "check: passed"

test: check verify-install ## The checks, a trial installation, and the tests with their coverage. DEVELOPMENT.md says what CI adds
	@python3 scripts/coverage.py

publish-check: test ## Also what must be decided before anyone else gets the files
	@python3 scripts/check.py --publish

install: ## Copy the pictures; PREFIX and DESTDIR say where
	@install -d "$(SHARE)/beonux/wallpapers" "$(SHARE)/licenses/beonux-wallpapers"
	@install -m0644 jpeg/*.jpg "$(SHARE)/beonux/wallpapers/"
	@install -m0644 LICENSE LICENSES/*.txt CREDITS.md data/wallpapers.toml "$(SHARE)/licenses/beonux-wallpapers/"

verify-install: ## Install into an empty folder and compare every picture
	@stage="$$(mktemp -d)" && trap 'rm -rf "$$stage"' EXIT && \
		$(MAKE) -s install DESTDIR="$$stage" && \
		for f in jpeg/*.jpg; do cmp "$$f" "$$stage$(PREFIX)/share/beonux/wallpapers/$${f#jpeg/}" || exit 1; done && \
		echo "verify-install: passed"

jpeg: ## Make the copies that are installed from the PNG masters (ImageMagick); a changed copy needs a new version
	@for f in wallpapers/*.png; do n="$${f#wallpapers/}"; \
		magick "$$f" -strip -sampling-factor 1x1 -quality 93 "jpeg/$${n%.png}.jpg" || exit 1; done
	@cd jpeg && shasum -a 256 *.jpg > SHA256SUMS

credits: ## Write CREDITS.md from data/wallpapers.toml
	@python3 scripts/credits.py --write

sizes: ## Write docs/BENCHMARKS.md from the pictures
	@python3 scripts/sizes.py --write

measure: ## Compare each JPEG with its master again (ImageMagick)
	@python3 scripts/sizes.py --measure

overview: ## Draw the picture of the README, for cloudcdn.pro (ImageMagick)
	@magick montage $(foreach n,balloon peak peacock gold boat jetty,wallpapers/$(n)-dark.png wallpapers/$(n)-light.png) \
		-resize 960x -geometry +8+8 -tile 2x -strip -quality 88 .github/overview.jpg

.PHONY: release
release: ## Make every file of a release twice, and compare. It sends nothing
	@python3 scripts/release.py try

.PHONY: licences
licences: ## Every file names its licence. Needs reuse
	@reuse lint --quiet
