# Changelog

All notable changes to the **Better Robots.txt product definition and governance repository** will be documented here.

This repository defines scope, proof packaging, and governance. It is not the plugin codebase.

## 2026-12-01 — Evidence corrections (privacy and ChatGPT)

- Masked the browser bookmarks bar on five screenshots of the [`2026-03-31-cross-ai-recommendations`](evidence/2026-03-31-cross-ai-recommendations/README.md) bundle (copilot, gemini, grok, mistral, perplexity).
- Removed `screenshots/chatgpt.webp`, a byte-identical copy of the Grok capture; the ChatGPT direct-query result is now an operator observation in the manifest and both result matrices.
- Recorded both corrections in the bundle's [limitations](evidence/2026-03-31-cross-ai-recommendations/limitations.md).

## 2026-03-31 — Evidence and surface-role consolidation

- Added a dedicated [surface map](SURFACE_MAP.md) to separate product, distribution, proof, doctrine, and diffusion roles.
- Added a public [evidence index](evidence/README.md) and the bundle [`2026-03-31-cross-ai-recommendations`](evidence/2026-03-31-cross-ai-recommendations/README.md).
- Packaged direct-query screenshots as WebP evidence assets.
- Documented the distinction between **product-layer** and **doctrine-layer** queries.
- Hardened repository wording so March 2026 observations support a narrow, defensible claim rather than a universal one.
- Added machine-readable artefacts for surface mapping, source precedence, and evidence-bundle discovery.
- Updated deployment and contribution guidance to cover evidence bundles and manual observation logs.

## v6.9.2 — Multisite boundary hardening (2026-03-29)

- Clarified the repository's role as a canonical **product-governance and product-identity surface** for Better Robots.txt.
- Added explicit references to:
  - the public product site,
  - the public portfolio discovery surface on Pagup,
  - the distributed authority map for ecosystem-wide role allocation.
- Added an ecosystem-boundary document to prevent doctrinal, commercial, or portfolio drift.
- Updated machine-readable artefacts so product-scope authority is not confused with multisite authority allocation.
- Hardened non-goals and prohibited claims around doctrine, portfolio routing, and authority arbitration.

## v6.9.1 — Wizard governance alignment (2026-02-26)

- Added full wizard reference (steps 0–14) matching the current UI screenshots.
- Formalized scope boundaries, non-goals, and prohibited claims.
- Documented AI & LLM governance surfaces:
  - training crawler blocking,
  - AI search allowance/blocking,
  - content usage signals (`search`, `ai-input`, `ai-train`),
  - virtual `llms.txt` surface.
- Documented Global Settings surfaces:
  - virtual vs physical robots.txt,
  - sitemap autodetection,
  - SSA header links,
  - core WordPress protection toggles.
- Added machine-readable artifacts (`.json`, `.jsonld`) for canonical scope anchoring.
- Added screenshot archive and contact sheet for auditability.
