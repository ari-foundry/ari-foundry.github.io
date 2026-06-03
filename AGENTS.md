# Ari Foundry Site Agent Guide

## Repository Identity

- Portal repository: https://github.com/ari-foundry/ari-foundry.github.io
- Public portal URL: https://ari-foundry.github.io
- Active core Ari repository: https://github.com/ari-foundry/ari
- Ari Foundry organization: https://github.com/ari-foundry

## Repository Role

This repository backs https://ari-foundry.github.io. It is the top-level Ari
Foundry ecosystem portal. It collects and routes Ari ecosystem projects.

This repository is not the source of truth for detailed project documentation.
Keep detailed docs with the project repositories that own them.

## Source-of-Truth Boundaries

Ari language, compiler, standard library, and developer docs live in
ari-foundry/ari. `docs/dev` remains Ari project-owned in ari-foundry/ari.

`arix` is a future separate package manager project.

`ari-lint`, `ari-lsp`, and editor docs are currently bundled in `ari` until
those projects split.

Do not invent new repositories or project URLs.

## Link Policy

Use canonical GitHub links when linking to current repositories.

Use https://github.com/ari-foundry/ari for the active core project.

Use https://github.com/ari-foundry/ari-foundry.github.io for this portal repo.

Use https://ari-foundry.github.io as the public portal URL.

Future projects such as `arix`, `ari-lint`, `ari-lsp`, and `ari-vscode` should
be marked as future or bundled until their repositories actually exist.

Do not link to guessed future repositories unless the repo exists or the user
explicitly asks to plan a future link.

## Allowed Content

This repo may contain:

- project map
- install entry points
- release links
- compatibility matrix
- links to project-specific docs
- project status summaries
- short portal summaries
- GitHub Pages deployment files
- lightweight site validation scripts

## Forbidden Content

Do not add:

- detailed Ari language docs
- compiler developer guide content
- standard library API reference
- arix manifest, lockfile, resolver, or registry specs
- lint rule documentation
- LSP protocol or capability documentation
- editor packaging documentation
- copied docs from ari-foundry/ari
- guessed project URLs for repos that do not exist yet

## Cross-Repo Policy

This repo may inspect ari-foundry/ari as a read-only reference.

Do not modify ari-foundry/ari from this repository.

If information from ari is needed, inspect it read-only and cite or link the
source in the site content.

Do not copy large sections of ari docs into this repo; link to them instead.

## Deployment Policy

GitHub Pages deployment should use GitHub Actions. The deployment workflow will
be added in a later step.

Do not add branch-based Pages assumptions.

Do not add a custom domain unless explicitly requested.

Initial public URL is https://ari-foundry.github.io.

## Workflow Policy

Keep changes small and scoped.

Prefer PRs over direct pushes to main.

Verify changed files before PR creation.

If working on a numbered step, do not include files from later steps.

Do not modify repositories outside ari-foundry/ari-foundry.github.io.
