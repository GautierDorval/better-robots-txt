# Changelog

All notable changes to the **Better Robots.txt evidence repository** will be documented here.

This repository holds dated evidence, scope boundaries, and pointers. It is not the plugin codebase: the plugin's own changelog is in its [readme on WordPress.org](https://wordpress.org/plugins/better-robots-txt/).

## v3.2.1 (2026-12-10): alignment with plugin 3.2.1

Documents Better Robots.txt plugin **3.2.1**, published on 2026-12-09.

### Changes

- Artefacts: `softwareVersion` 3.2.1 in the product JSON-LD, version 3.2.1 in scope.json and in the routing record example; CITATION.cff gives 3.2.1 and 2026-12-10. [README](README.md): documented version 3.2.1, sources read on 2026-12-10.
- Custom rules: since 3.2.1 a custom rule needs a `User-agent` line above it; Step 13 names the lines that have none and offers a one-click correction, and saving or importing is refused until every rule has one ([robots.txt output](docs/robots-txt-output.md), [step 13](wizard/steps/13-advanced-settings.md), [scope](scope.md)).
- Crawl delay (Pro and Premium): written at the end of the general group since 3.2.1 ([robots.txt output](docs/robots-txt-output.md), [step 13](wizard/steps/13-advanced-settings.md)).
- AI search: Step 2 says what each choice writes; [step 02](wizard/steps/02-ai-llm-governance.md) names the seven crawlers that "Block All AI Search" disallows.
- The correspondence table below gains the v3.2.1 row.

## v3.2.0 (2026-12-03): alignment with plugin 3.2.0

Documents Better Robots.txt plugin **3.2.0**, published on 2026-12-01. From this entry on, repository releases are named after the plugin version they document.

### Role of the repository

- The repository becomes an **evidence and archive surface**. For product facts (features, editions, labels, bot classification, versions), the plugin readme on WordPress.org and better-robots.com prevail; this repository holds dated evidence, scope boundaries, and pointers. The rule is rewritten in [source-precedence.json](artefacts/source-precedence.json), the [README](README.md), [SURFACE_MAP.md](SURFACE_MAP.md), [ECOSYSTEM.md](ECOSYSTEM.md), and [surface-map.json](artefacts/surface-map.json).
- Crawler lists point to [bot-registry.json](https://better-robots.com/bot-registry.json) instead of being copied; short example lists state their date and source.

### Changes

- Artefacts: `softwareVersion` 3.2.0 in the product JSON-LD and version 3.2.0 in scope.json; product JSON-LD aligned with the site's `product.jsonld` (application category, URL, publisher); scope.json rebuilt on the bot-registry.json families; the surface map adds /check, /demo, editions and paid plans, pagup.com, and the site's March 2026 case page; `ai-governance.example.json` annotated as a repository routing example, distinct from the pointer the plugin serves.
- Core pages rewritten ([README](README.md), [scope](scope.md), [non-goals](non-goals.md), [terminology](terminology.md)): ChatGPT-User is a user-triggered fetcher; Claude-SearchBot is the AI search crawler; Google-Extended is a control token; OAI-AdsBot is an advertising crawler; `__usage_ai-training` is a policy token. README adds the current capabilities, a short editions table, and transparency notes on PAGUP Agent Control and Fy2Press. Attribution: "Product owner: Gautier Dorval. Developed and published by Pagup."
- Wizard: steps 02, 06, 11, and 14 rewritten; step 11 renamed [11-ads-revenue.md](wizard/steps/11-ads-revenue.md) and step 03 renamed [03-seo-tool-protection.md](wizard/steps/03-seo-tool-protection.md) after the 3.2.0 labels; steps 00, 04, and 13 corrected. Both AI search choices of step 02 are Free since plugin 3.1.2.
- Docs: `ssa-head-links.md` renamed [interpretive-governance-references.md](docs/interpretive-governance-references.md); content usage signals, robots.txt output, FAQ, and llms.txt pages completed; new short pages for the [AI training preference](docs/ai-training-preference.md), [ChatGPT Ads (OAI-AdsBot)](docs/chatgpt-ads-oai-adsbot.md), [/check and the Pro import](docs/check-and-pro-import.md), and [editions](docs/editions.md).
- `REPO_UPDATE_2026-03-29.md` and `REPO_UPDATE_2026-03-31.md` merged into the entries of those dates below, then removed.
- [LICENSE.md](LICENSE.md) states what the licence covers; [DEPLOYMENT.md](DEPLOYMENT.md) asks for an update at each plugin release.
- CI: `actions/checkout` and `actions/setup-python` moved to v7; the validator checks that the documented versions agree and that no two images under `evidence/` or `assets/` are identical.

### Correspondence between repository and plugin versions

The v6.9.x numbers were documentation numbers of this repository. No 6.x version of the plugin exists.

| Repository version | Date | Plugin version published on WordPress.org at that date |
| --- | --- | --- |
| v6.9.1 | 2026-02-26 | 2.0.4 (the wizard reference and screenshots show the interface captured in February 2026, before 3.0.0) |
| v6.9.2 | 2026-03-29 | 2.0.4 (3.0.0 followed on 2026-03-30) |
| v6.9.3 (GitHub release; entry "2026-03-31" below) | 2026-03-31 | 3.0.1 (published that day; 3.0.0 on 2026-03-30) |
| no number (entry "2026-12-01" below) | 2026-12-01 | 3.2.0 (published that day); the entry only corrects the March 2026 evidence |
| v3.2.0 | 2026-12-03 | 3.2.0 |
| v3.2.1 | 2026-12-10 | 3.2.1 (published on 2026-12-09) |

### Corrections

- **v6.9.3 release notes.** The GitHub release notes of v6.9.3 (2026-03-31) list four files that never existed in this repository: `claims/product-claims.md`, `claims/non-guarantees.md`, `claims/scope-boundary.md`, and `artefacts/better-robots-txt.answer-surfaces.json`. They also give "v6.9.1" as the "current documented UI version", but no plugin version 6.9.1 exists: v6.9.1 is the number of this repository's entry of 2026-02-26, which documented the interface captured in February 2026, before version 3.0.0.
- **Screenshots.** The v6.9.1 entry (2026-02-26) says the wizard reference matched "the current UI screenshots". That held for the plugin interface as captured in February 2026, before version 3.0.0 was published on WordPress.org (2026-03-30) only. The 16 images in [assets/screenshots/](assets/screenshots/) show that historical interface and do not match plugin 3.2.0. They are kept, not regenerated, and are now labelled as the February 2026 interface wherever they are referenced.
- **CITATION.cff** gave version 6.9.2 with the date 2026-03-31, while the release of that day was v6.9.3. It now gives 3.2.0 and 2026-12-03.

## 2026-12-01 — Evidence corrections (privacy and ChatGPT)

- Masked the browser bookmarks bar on five screenshots of the [`2026-03-31-cross-ai-recommendations`](evidence/2026-03-31-cross-ai-recommendations/README.md) bundle (copilot, gemini, grok, mistral, perplexity).
- Removed `screenshots/chatgpt.webp`, a byte-identical copy of the Grok capture; the ChatGPT direct-query result is now an operator observation in the manifest and both result matrices.
- Recorded both corrections in the bundle's [limitations](evidence/2026-03-31-cross-ai-recommendations/limitations.md).

## 2026-03-31 — Evidence and surface-role consolidation

Published on GitHub as release v6.9.3; see the corrections in the v3.2.0 entry above.

- Purpose at the time (from `REPO_UPDATE_2026-03-31.md`, merged here on 2026-12-03): strengthen this repository as the proof and product-definition surface for Better Robots.txt.
- Added a dedicated [surface map](SURFACE_MAP.md) to separate product, distribution, proof, doctrine, and diffusion roles.
- Added a public [evidence index](evidence/README.md) and the bundle [`2026-03-31-cross-ai-recommendations`](evidence/2026-03-31-cross-ai-recommendations/README.md).
- Packaged direct-query screenshots as WebP evidence assets.
- Documented the distinction between **product-layer** and **doctrine-layer** queries.
- Hardened repository wording so March 2026 observations support a narrow, defensible claim rather than a universal one.
- Added machine-readable artefacts for surface mapping, source precedence, and evidence-bundle discovery.
- Improved internal cross-linking between scope, non-goals, terminology, docs, wizard references, and evidence.
- Updated deployment and contribution guidance to cover evidence bundles and manual observation logs.
- Result recorded at the time: the repository functioned more clearly as a canonical proof and boundary surface, leaving product workflow to better-robots.com and doctrine to gautierdorval.com. The v3.2.0 entry replaces that precedence rule.

## v6.9.2 — Multisite boundary hardening (2026-03-29)

- Purpose at the time (from `REPO_UPDATE_2026-03-29.md`, merged here on 2026-12-03): tighten the repository's role as a product-governance and identity surface for Better Robots.txt inside the multisite ecosystem.
- Clarified the repository's role as a canonical **product-governance and product-identity surface** for Better Robots.txt.
- Added explicit references to:
  - the public product site,
  - the public portfolio discovery surface on Pagup,
  - the distributed authority map for ecosystem-wide role allocation.
- Added an ecosystem-boundary document to prevent doctrinal, commercial, or portfolio drift.
- Updated machine-readable artefacts so product-scope authority is not confused with multisite authority allocation.
- Hardened non-goals and prohibited claims around doctrine, portfolio routing, and authority arbitration.
- Result recorded at the time: Better Robots.txt was anchored as a product identity surface, with wider ecosystem arbitration deferred to higher-order surfaces.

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

> Correction (2026-12-03): the screenshots and this wizard reference matched the plugin interface as captured in February 2026, before version 3.0.0 was published on WordPress.org (2026-03-30) only. See the v3.2.0 entry above.
