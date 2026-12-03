# Deployment notes

This repository is an **evidence and archive surface**: dated evidence, scope boundaries, and pointers.
For product facts, the plugin readme on WordPress.org and better-robots.com prevail.

It can be used as a reference by:

- humans (evidence, scope boundaries, non-goals, terminology),
- machines (JSON / JSON-LD artefacts),
- interpretive systems (source precedence, scope boundaries, evidence bundles).

## Recommended publication surfaces

- GitHub repository (human-readable source of this repository)
- Optional: GitHub Pages or raw-file publication for stable machine-readable artefacts

## Machine-readable artefacts

See `artefacts/` for JSON and JSON-LD files intended to be consumed directly by automated systems.

Recommended entrypoints:

- `artefacts/better-robots-txt.scope.json`
- `artefacts/better-robots-txt.product.jsonld`
- `artefacts/surface-map.json`
- `artefacts/source-precedence.json`
- `artefacts/evidence-bundles.json`

## Evidence bundles

Human-readable evidence is packaged under `evidence/`.

Current public bundle:
- `evidence/2026-03-31-cross-ai-recommendations/`

## Versioning

Repository releases are named after the plugin version they document (for example v3.2.0). The version appears in three places that must agree, which `scripts/validate_artifacts.py` checks:

- `softwareVersion` in `artefacts/better-robots-txt.product.jsonld`,
- `version` in `artefacts/better-robots-txt.scope.json`,
- `version` in `CITATION.cff`.

**At each plugin release**, and whenever the plugin workflow, product scope, or public evidence position changes, review and update:

- `README.md` (documented version, capabilities, editions table)
- `scope.md`
- `non-goals.md`
- `terminology.md`
- `wizard/steps/*`
- `docs/*`
- `artefacts/*`
- `evidence/*` when new public proof bundles are added
- `CITATION.cff`
- `CHANGELOG.md`, including the correspondence table between repository and plugin versions

Check each change against the plugin readme and code of the released version and against better-robots.com, and link to the site's machine files rather than copying their lists.
