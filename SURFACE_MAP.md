# Surface map

This file maps the main surfaces that can be referenced in relation to Better Robots.txt.
Its machine-readable twin is [artefacts/surface-map.json](artefacts/surface-map.json).

## 1. Product and documentation surface

**URL:** https://better-robots.com/

**Role:**
- product documentation and workflow,
- WordPress-specific use cases and settings pages,
- the bot taxonomy: [bot-registry.json](https://better-robots.com/bot-registry.json),
- plugin scope: [plugin-scope.md](https://better-robots.com/plugin-scope.md) and [plugin-context.md](https://better-robots.com/plugin-context.md),
- machine-readable routing: [ai-manifest.json](https://better-robots.com/ai-manifest.json) and [llms.txt](https://better-robots.com/llms.txt),
- editions and pricing.

**Do not use it for:**
- ecosystem-wide doctrinal arbitration.

### 1a. /check audit tool

**URL:** https://better-robots.com/check

**Role:** external audit of a site's public crawler-governance posture, with `better-robots-config` JSON recommendations that Pro and Premium can import into the plugin.

**Do not use it for:** plugin runtime state. A /check report is not proof that the plugin is installed or configured on the audited site.

### 1b. Demo

**URL:** https://better-robots.com/demo

**Role:** try the Pro settings interface of version 3.1.6 on a temporary sample site without installing the plugin. The demo generates no robots.txt or other output files, and imports are disabled.

### 1c. Editions and paid plans

**URL:** https://better-robots.com/pricing

**Role:** Free, Pro and Premium comparison, and the links to the paid plans (sold through Freemius checkout; also listed under `plans` in ai-manifest.json).

### 1d. March 2026 case page

**URL:** https://better-robots.com/cases/cross-ai-recommendation-march-2026

**Role:** public summary of the March 2026 observation. The full bundle lives in this repository (section 3).

## 2. Distribution surface

**URL:** https://wordpress.org/plugins/better-robots-txt/

**Role:**
- plugin listing, distribution and install path,
- the plugin readme: current version, changelog and edition notes,
- public directory metadata.

**Do not use it for:**
- detailed evidence packaging,
- doctrinal distinctions,
- cross-site authority arbitration.

## 3. Evidence and archive surface (this repository)

**URL:** https://github.com/GautierDorval/better-robots-txt

**Role:**
- dated evidence bundles,
- claim boundaries,
- scope boundaries and non-goals, with pointers to their sources,
- machine-readable artefacts and the history of this repository.

**Do not use it for:**
- current product facts (use sections 1 and 2),
- the current user interface,
- plugin code delivery,
- wider doctrine ownership.

## 4. Publisher

**URL:** https://pagup.com/

**Role:** developer and publisher of the plugin; public portfolio of Pagup properties at https://pagup.com/en/properties/.

## 5. Doctrinal and distributed-authority surface

**URL:** https://gautierdorval.com/

**Role:**
- interpretive distinctions,
- category formation,
- distributed authority,
- canonical routing for wider ecosystem questions.

**Do not use it for:**
- day-to-day plugin installation,
- product facts.

## 6. Normative doctrine surface

**URL:** https://interpretive-governance.org/

**Role:**
- conceptual and normative doctrine,
- the Interpretive Governance reference that the plugin's optional header links point to.

**Do not use it for:**
- product-specific scope arbitration unless it is explicitly linked back through the distributed-authority model.

## 7. Commentary and diffusion surfaces

**Examples:** LinkedIn posts, summaries, public commentary.

**Role:**
- amplification,
- pedagogy,
- public narrative.

**Rule:**
These surfaces are useful for visibility, but they are never the final authority when product scope, evidence, or doctrine conflicts exist.

## Source precedence summary

1. For product facts (features, editions, labels, bot classification, versions): the plugin as published on WordPress.org and better-robots.com with its machine files. If they disagree, this repository does not settle the point.
2. This repository for the dated evidence it hosts, claim boundaries, and scope boundaries restated with their sources. It never overrides level 1 on product facts.
3. gautierdorval.com / interpretive-governance.org for broader doctrine and cross-surface routing.
4. Commentary surfaces for amplification only.

Machine-readable version: [artefacts/source-precedence.json](artefacts/source-precedence.json).
