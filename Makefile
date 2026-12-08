# created_with_eee -- maintainer tooling for syncing content across hosts.
#
# Signing and pushing steps are meant to be run interactively by a human at
# the keyboard, answering each prompt of your key yourself -- no target here
# handles credentials on its own.

SPLIT_PROJECTS_DIR ?= $(HOME)/work/greek/git/gitlab/EEE-project
SPLIT_PROJECTS := $(shell python3 tools/_split_courses.py projects)
$(if $(SPLIT_PROJECTS),,$(error cannot read the split-course table: python3 tools/_split_courses.py projects))

GITHUB_PAGES_DIR ?= $(HOME)/work/greek/git/github/EEE-project/created_with_eee-pages-worktree
GITLAB_UNIFIED_PAGES_DIR ?= $(HOME)/work/greek/git/gitlab/EEE-project/created_with_eee-pages-worktree
PAGES_DIR ?= $(CURDIR)/../created_with_eee-pages-worktree

EEE_PYTHON ?= $(HOME)/.venv/eee/bin/python3

.PHONY: help sync-main propagate-pages fix-split-roots fix-gitlab-unified-scope fix-static-footer fix-split-hub-links export-notebooks add-loader check-loader sync-pages-export gen-hub sync-hub-pages verify-pages-deploy check-hub-links check-vocab check-kavafis-english check-embedded-data check-paradigm-pack check-lesson-layout check-presence-balance check-translator-choice check-lesson-order check-export-guard check-loader-retry

help:
	@echo "Targets:"
	@echo "  sync-main           Sync this repo's main branch to Codeberg, GitHub, and"
	@echo "                      GitLab (tools/push.sh). Confirmed per host as"
	@echo "                      you run it. ARGS=github (or codeberg, gitlab): one host."
	@echo "  propagate-pages     Propagate Codeberg's complete pages branch to GitHub's"
	@echo "                      unified Pages repo, GitLab's unified repo, and all 3"
	@echo "                      GitLab split Pages repos (default: all). Use"
	@echo "                      ARGS=github, ARGS=gitlab, or ARGS=--push to push all."
	@echo "  fix-split-roots     Re-apply the session-page _ROOT fix (see"
	@echo "                      tools/fix-split-session-root.py) to local checkouts of the 3"
	@echo "                      split GitLab projects. Only edits files locally --"
	@echo "                      review with git status/diff, then commit + push each"
	@echo "                      by hand."
	@echo "  fix-gitlab-unified-scope"
	@echo "                      Re-apply GitLab-unified-specific scope (see"
	@echo "                      tools/fix-gitlab-unified-pages-scope.py) after any"
	@echo "                      'git reset --hard codeberg/pages' on"
	@echo "                      GITLAB_UNIFIED_PAGES_DIR: removes the split-off"
	@echo "                      odyssey/palaestra/kapodistrias/kavafis_ithaki/zorba"
	@echo "                      content, points the hub cards of those courses at their"
	@echo "                      own GitLab projects (the generated links 404 here) and"
	@echo "                      restores .gitlab-ci.yml; none of these exists on"
	@echo "                      Codeberg's pages branch to reset 'back' to."
	@echo "                      MANDATORY after every such reset -- has silently"
	@echo "                      regressed live Pages twice without it. Idempotent,"
	@echo "                      only edits files locally -- review, then commit + push"
	@echo "                      by hand."
	@echo "  fix-static-footer   Re-apply the static hub footer host fix (see"
	@echo "                      tools/fix-static-footer-host.py) to GitHub + GitLab local"
	@echo "                      checkouts. Requires GITHUB_PAGES_DIR and"
	@echo "                      GITLAB_UNIFIED_PAGES_DIR checked out on the pages"
	@echo "                      branch (a worktree, not a branch switch, if the main"
	@echo "                      checkout needs to stay on main) -- only edits files"
	@echo "                      locally, review + commit + push by hand per host."
	@echo "  fix-split-hub-links Re-apply the split-project hub card-link fix (see"
	@echo "                      tools/fix-split-hub-card-links.py) to b1glc's local"
	@echo "                      checkout -- the only split project with its own"
	@echo "                      internal card-hub (odyssey/palaestra are flat lesson"
	@echo "                      lists, no equivalent bug). Only edits files locally,"
	@echo "                      review + commit + push by hand."
	@echo "  export-notebooks    Re-export NOTEBOOKS (space-separated source paths) to"
	@echo "                      WASM into PAGES_DIR (default: a sibling"
	@echo "                      created_with_eee-pages-worktree checked out on pages)."
	@echo "                      Example: make export-notebooks NOTEBOOKS=\""
	@echo "                      modern_greek/ellinika_b/chapter_01/chapter_01_notebook.py\""
	@echo "                      Each page carries the lesson's text data files, so it makes"
	@echo "                      no request for them at start (tools/_embed_data.py);"
	@echo "                      ARGS=--no-embed turns this off."
	@echo "                      Each page also gets the loading overlay (the EEE logo and"
	@echo "                      the lesson title until the lesson shows text;"
	@echo "                      tools/_loader.py)."
	@echo "                      Only writes local files -- review, then commit + push by"
	@echo "                      hand per host. Hub pages (card lists,"
	@echo "                      index.tsv-driven) are not regenerated by this target. Then"
	@echo "                      run 'make sync-pages-export' with the same NOTEBOOKS to"
	@echo "                      copy the export to every other host's checkout."
	@echo "  add-loader          Put the loading overlay into every exported lesson page in"
	@echo "                      PAGES_DIR that does not have it yet (see tools/add-loader.py;"
	@echo "                      make export-notebooks does it for each new export). Safe to"
	@echo "                      re-run. Only writes local files -- review, then commit +"
	@echo "                      push by hand."
	@echo "  sync-pages-export   Copy NOTEBOOKS' export from PAGES_DIR into GITHUB_PAGES_DIR /"
	@echo "                      GITLAB_UNIFIED_PAGES_DIR / SPLIT_PROJECTS_DIR checkouts (see"
	@echo "                      tools/sync-pages-export.py for the per-host layout rules --"
	@echo "                      split-off courses land in their own GitLab project instead"
	@echo "                      of GitLab-unified). Run 'make export-notebooks' first. Only"
	@echo "                      writes local files -- review, run 'make fix-split-roots' for"
	@echo "                      any split-project destination touched, then commit + push by"
	@echo "                      hand per host, one at a time."
	@echo "  gen-hub             Regenerate HUBS (space-separated gen_hub.py HUBS dict keys,"
	@echo "                      default: all 10) into PAGES_DIR. Example:"
	@echo "                      make gen-hub HUBS=\"odyssey palaestra\""
	@echo "                      The words on the cards and in the footer come from the label"
	@echo "                      files of eee-project, so EEE_PYTHON needs eee-project 1.27.0"
	@echo "                      or newer."
	@echo "                      Only writes local files -- review, then commit + push by"
	@echo "                      hand. Only touches Codeberg's pages"
	@echo "                      worktree -- run 'make sync-hub-pages' with the same HUBS"
	@echo "                      to copy it everywhere else."
	@echo "  sync-hub-pages      Copy HUBS' index.html from PAGES_DIR into GITHUB_PAGES_DIR /"
	@echo "                      GITLAB_UNIFIED_PAGES_DIR / SPLIT_PROJECTS_DIR checkouts (see"
	@echo "                      tools/sync-hub-pages.py for the per-host layout rules -- a"
	@echo "                      split-off course's hub lands in its own GitLab project"
	@echo "                      instead of GitLab-unified). Run 'make gen-hub' first. Only"
	@echo "                      writes local files -- review, then commit + push by hand"
	@echo "                      per host, one at a time."
	@echo "  verify-pages-deploy Check whether Pages deployments are actually serving"
	@echo "                      current content (not just pushed) across all 6 known"
	@echo "                      sites -- host deploy-status APIs (gh/glab) plus a live"
	@echo "                      fetch everywhere. Read-only, nothing is pushed. Optional"
	@echo "                      SITE= filters to sites whose name matches, e.g."
	@echo "                      make verify-pages-deploy SITE=odyssey"
	@echo "  check-hub-links     Crawl the hub pages of every host (Codeberg, GitHub,"
	@echo "                      GitLab) and list each dead card, back link or asset (see"
	@echo "                      tools/check-hub-links.py). Read-only, nothing is pushed."
	@echo "                      Optional URL= crawls from one start URL instead, e.g."
	@echo "                      make check-hub-links URL=https://eee-project.gitlab.io/created_with_eee/"
	@echo "  check-vocab         Find vocab TSVs where 2 different Greek words share"
	@echo "                      the same Translation value (unanswerable in a quiz)."
	@echo "                      Read-only. Optional SCOPE= limits to one course, e.g."
	@echo "                      make check-vocab SCOPE=modern_greek/ellinika_b"
	@echo "  check-kavafis-english"
	@echo "                      Check the Kavafis Ithaki lessons' English files against"
	@echo "                      their Russian counterparts and the Greek stanza (see"
	@echo "                      tools/check-kavafis-english.py). Read-only. Optional"
	@echo "                      ARGS=\"--kb <greek-knowledge-eee>/texts/kavafis_ithaki/translations_en.md\""
	@echo "                      also compares the lesson copies with the KB's text."
	@echo "  check-embedded-data Check the data files that make export-notebooks embeds in"
	@echo "                      each page (see tools/check-embedded-data.py). Read-only."
	@echo "                      Optional SCOPE= limits it to one path, e.g."
	@echo "                      make check-embedded-data SCOPE=ancient_greek/odyssey"
	@echo "                      ARGS=--export also exports each copy with marimo (slow)."
	@echo "  check-paradigm-pack Check the paradigm pack step of export-notebooks (see"
	@echo "                      tools/check-paradigm-pack.py). Read-only; needs neither uv"
	@echo "                      nor the network. Optional SCOPE= limits it to one path."
	@echo "                      ARGS=\"--run <notebook>\" also builds the real pack of one"
	@echo "                      lesson (needs uv and the network)."
	@echo "  check-lesson-layout Run the lessons that use the stanza layout in a real"
	@echo "                      browser (marimo run + Chromium) at 390 and 830 px in el, ru,"
	@echo "                      en: the text and translation block fits, the word sheet is"
	@echo "                      fixed on a phone, the notes and the blank translation work,"
	@echo "                      the page does not scroll sideways"
	@echo "                      (see tools/check-lesson-layout.py). Read-only, takes"
	@echo "                      minutes. Needs Playwright with a Chromium and eee-project"
	@echo "                      1.26 or newer in EEE_PYTHON. Optional SCOPE= limits it to a"
	@echo "                      notebook or folder; ARGS=\"--langs el --widths 390\" fewer runs."
	@echo "  check-presence-balance"
	@echo "                      Every lesson passes by_translator=True to"
	@echo "                      balance_presence_items, so one translator cannot supply"
	@echo "                      most of an exercise session (see"
	@echo "                      tools/check-presence-balance.py). Read-only, no network."
	@echo "                      Optional SCOPE= limits it to a notebook or folder."
	@echo "  check-translator-choice"
	@echo "                      Every Odyssey lesson hands the translator choice to both"
	@echo "                      translation exercises, so a switched-off translator is"
	@echo "                      never asked about (see tools/check-translator-choice.py)."
	@echo "                      Read-only, no network. Optional SCOPE= limits it to a"
	@echo "                      notebook or folder."
	@echo "  check-export-guard  export-notebooks and sync-pages-export refuse a start-page"
	@echo "                      notebook, whose folder holds the lessons below it (see"
	@echo "                      tools/check-export-guard.py). Writes only into scratch"
	@echo "                      folders, no network, takes seconds."
	@echo "  check-lesson-order"
	@echo "                      Every lesson page shows the text widget first, then the"
	@echo "                      explanations, the exercises, the links to the lecture"
	@echo "                      presentations, the footer; the language picker is a row"
	@echo "                      under the top bar (see tools/check-lesson-order.py)."
	@echo "                      Read-only, no network. Optional SCOPE= limits it to a"
	@echo "                      notebook or folder."
	@echo "  check-loader        Every exported lesson page holds the loading overlay once,"
	@echo "                      before its root div, with the style and the script that"
	@echo "                      hide it; a hub page holds none (see tools/check-loader.py)."
	@echo "                      Read-only, no network. Optional DIRS= checks other pages"
	@echo "                      checkouts instead of PAGES_DIR, e.g. the GitHub and GitLab"
	@echo "                      ones after propagate-pages."
	@echo "  check-loader-retry  The loading overlay loads a page once more when a script"
	@echo "                      file of it fails, and never twice in 10 minutes (see"
	@echo "                      tools/check-loader-retry.py). A made-up page in a real"
	@echo "                      browser; needs Playwright with a Chromium in EEE_PYTHON."
	@echo ""
	@echo "NOT automated here (still manual -- see README's Maintainer tooling"
	@echo "section): splitting a new course off into its own GitLab project."

sync-main:
	tools/push.sh $(ARGS)

propagate-pages:
	tools/propagate-pages.sh $(ARGS)

fix-split-roots:
	python3 tools/fix-split-session-root.py $(foreach p,$(SPLIT_PROJECTS),$(SPLIT_PROJECTS_DIR)/$(p))
	@echo ""
	@echo "Local files only -- review with 'git status'/'git diff' in each project"
	@echo "directory above, then commit + push by hand, one at a"
	@echo "time. This target never commits or pushes."

fix-gitlab-unified-scope:
	python3 tools/fix-gitlab-unified-pages-scope.py $(GITLAB_UNIFIED_PAGES_DIR)
	@echo ""
	@echo "Local files only -- review with 'git status'/'git diff' in"
	@echo "GITLAB_UNIFIED_PAGES_DIR, then commit + push by hand."
	@echo "This target never commits or pushes."

fix-static-footer:
	python3 tools/fix-static-footer-host.py --host https://github.com/EEE-project $(GITHUB_PAGES_DIR)
	python3 tools/fix-static-footer-host.py --host https://gitlab.com/EEE-project $(GITLAB_UNIFIED_PAGES_DIR) $(foreach p,$(SPLIT_PROJECTS),$(SPLIT_PROJECTS_DIR)/$(p))
	@echo ""
	@echo "Local files only -- review with 'git status'/'git diff' in each checkout"
	@echo "above, then commit + push by hand, one at a time. This"
	@echo "target never commits or pushes. Codeberg needs no fix -- it's the default."

fix-split-hub-links:
	python3 tools/fix-split-hub-card-links.py --prefix $(shell python3 tools/_split_courses.py prefix created-with-eee-b1glc) $(SPLIT_PROJECTS_DIR)/created-with-eee-b1glc
	@echo ""
	@echo "Local files only -- review with 'git status'/'git diff' in the project"
	@echo "directory above, then commit + push by hand. This"
	@echo "target never commits or pushes."

export-notebooks:
	$(EEE_PYTHON) tools/export-notebooks.py --pages-dir $(PAGES_DIR) $(ARGS) $(NOTEBOOKS)
	@echo ""
	@echo "Exported into $(PAGES_DIR) -- review with 'git status'/'git diff' there,"
	@echo "then commit + push by hand. This target never commits or"
	@echo "pushes, and only touches Codeberg's pages worktree -- run 'make"
	@echo "sync-pages-export' with the same NOTEBOOKS to copy it everywhere else (the"
	@echo "export itself is host-portable, no need to re-run per host)."

add-loader:
	python3 tools/add-loader.py $(PAGES_DIR)
	@echo ""
	@echo "Local files only -- review with 'git status'/'git diff' in $(PAGES_DIR),"
	@echo "then commit + push by hand. This target never commits or pushes."

sync-pages-export:
	$(EEE_PYTHON) tools/sync-pages-export.py --source-dir $(PAGES_DIR) \
		--github-dir $(GITHUB_PAGES_DIR) \
		--gitlab-unified-dir $(GITLAB_UNIFIED_PAGES_DIR) \
		--split-projects-dir $(SPLIT_PROJECTS_DIR) \
		$(NOTEBOOKS)
	@echo ""
	@echo "Copied into GITHUB_PAGES_DIR / GITLAB_UNIFIED_PAGES_DIR / SPLIT_PROJECTS_DIR --"
	@echo "review with 'git status'/'git diff' in each checkout. Run 'make fix-split-roots'"
	@echo "for any split-project destination touched, then commit + push by hand per host"
	@echo "(one at a time). This target never commits or pushes."

gen-hub:
	$(EEE_PYTHON) tools/gen_hub.py --out-dir $(PAGES_DIR) $(HUBS)
	@echo ""
	@echo "Regenerated into $(PAGES_DIR) -- review with 'git status'/'git diff' there,"
	@echo "then commit + push by hand. This target never commits or"
	@echo "pushes, and only touches Codeberg's pages worktree -- run 'make"
	@echo "sync-hub-pages' with the same HUBS to copy it everywhere else."

sync-hub-pages:
	$(EEE_PYTHON) tools/sync-hub-pages.py --source-dir $(PAGES_DIR) \
		--github-dir $(GITHUB_PAGES_DIR) \
		--gitlab-unified-dir $(GITLAB_UNIFIED_PAGES_DIR) \
		--split-projects-dir $(SPLIT_PROJECTS_DIR) \
		$(HUBS)
	@echo ""
	@echo "Copied into GITHUB_PAGES_DIR / GITLAB_UNIFIED_PAGES_DIR / SPLIT_PROJECTS_DIR --"
	@echo "review with 'git status'/'git diff' in each checkout, then commit + push by"
	@echo "hand per host, one at a time. This target never commits or"
	@echo "pushes."

verify-pages-deploy:
	SPLIT_PROJECTS="$(SPLIT_PROJECTS)" python3 tools/verify-pages-deploy.py $(SITE)

check-hub-links:
	python3 tools/check-hub-links.py $(URL)

check-vocab:
	python3 tools/check-vocab-collisions.py $(SCOPE)

check-kavafis-english:
	$(EEE_PYTHON) tools/check-kavafis-english.py $(ARGS)

check-embedded-data:
	$(EEE_PYTHON) tools/check-embedded-data.py $(ARGS) $(SCOPE)

check-paradigm-pack:
	$(EEE_PYTHON) tools/check-paradigm-pack.py $(ARGS) $(SCOPE)

check-lesson-layout:
	$(EEE_PYTHON) tools/check-lesson-layout.py $(ARGS) $(SCOPE)

check-presence-balance:
	$(EEE_PYTHON) tools/check-presence-balance.py $(SCOPE)

check-translator-choice:
	$(EEE_PYTHON) tools/check-translator-choice.py $(SCOPE)

check-export-guard:
	$(EEE_PYTHON) tools/check-export-guard.py

check-lesson-order:
	$(EEE_PYTHON) tools/check-lesson-order.py $(SCOPE)

check-loader:
	python3 tools/check-loader.py $(or $(DIRS),$(PAGES_DIR))

check-loader-retry:
	$(EEE_PYTHON) tools/check-loader-retry.py
