# Better Robots.txt

Better Robots.txt is a WordPress plugin for **guided crawl governance**. It generates a reviewable `robots.txt` and related policy signals from presets and modules, and shows the result before you save.

This repository is the **evidence and archive surface** for Better Robots.txt: dated evidence, scope boundaries, non-goals, and pointers to the sources that state product facts.
It is **not** the plugin codebase, and it is **not** the authority for current product facts.

**Documented plugin version: 3.2.1**, published on 2026-12-09. The current version and the full changelog are in the [plugin readme on WordPress.org](https://wordpress.org/plugins/better-robots-txt/).

## Where product facts live

For product facts (features, editions, labels, bot classification, versions), the plugin and better-robots.com prevail over this repository.

| Question | Source that prevails |
| --- | --- |
| Current version, changelog, edition notes | [Plugin readme on WordPress.org](https://wordpress.org/plugins/better-robots-txt/) |
| Product documentation and settings | [better-robots.com](https://better-robots.com/) |
| How a crawler or token is classified | [bot-registry.json](https://better-robots.com/bot-registry.json) |
| Plugin scope and the /check boundary | [plugin-scope.md](https://better-robots.com/plugin-scope.md), [plugin-context.md](https://better-robots.com/plugin-context.md) |
| Machine-readable routing | [ai-manifest.json](https://better-robots.com/ai-manifest.json), [llms.txt](https://better-robots.com/llms.txt) |
| Editions and pricing | [better-robots.com/pricing](https://better-robots.com/pricing) |
| Dated evidence and its claim boundaries | **This repository** |

## What Better Robots.txt does (plugin 3.2.1)

Sources: the plugin readme 3.2.1 and better-robots.com, read on 2026-12-10.

- **Guided wizard.** Fifteen steps (0 to 14), four starting modes (Essential, AI-First, Fortress, Custom), and a final Review & Save step with a preview of the generated `robots.txt` and the changes since the last save.
- **Classic crawl control.** Search engine visibility, SEO tool crawlers, bad bots, archive services, spam and feed paths, crawl traps, WooCommerce cleanup, CSS, JavaScript and images, social preview crawlers, `ads.txt` and `app-ads.txt`, crawl-delay and custom rules.
- **Separate AI crawler families.** AI training crawlers and control tokens, AI search and discovery crawlers, user-triggered fetchers, and the advertising crawler OAI-AdsBot are handled separately. The classification follows [bot-registry.json](https://better-robots.com/bot-registry.json); see [terminology](terminology.md).
- **ChatGPT Ads (OAI-AdsBot).** Since 3.1.8, a dedicated policy in Step 11 (Ads & Revenue), in every edition: follow existing rules, allow public pages while keeping site exclusions, or disallow. Saving stops when custom rules contradict the choice.
- **Shared AI training preference.** Since 3.2.0, a choice in Step 2, in every edition: express no preference, a refusal, or a favourable preference with the `__usage_ai-training` policy token. Pro and Premium add path exceptions. A preference does not block access and is not a licence.
- **Custom rules with a `User-agent` line.** Since 3.2.1, a custom rule needs a `User-agent` line above it: Step 13 names the lines that have none and the group they would join, one click writes `User-agent: *` above them, and saving or importing is refused until every rule has one. In Pro and Premium the crawl delay is written inside the general group.
- **Pro and Premium modules.** Per-crawler AI rules, custom AI crawlers, content usage signals (`Content-signal` with `search`, `ai-input`, `ai-train`), a virtual `llms.txt`, a physical `robots.txt` file, and sitemap auto-detection.
- **/check import.** In Pro and Premium, recommendations from the external [/check](https://better-robots.com/check) audit can be imported, with a preview, a backup, an import history, and a 7-day rollback.
- **Interpretive Governance references.** An optional Global Settings choice adds link relations in the HTML header and serves a local `/.well-known/ai-governance.json` pointer.
- **Demo.** The [interactive demo](https://better-robots.com/demo) shows the Pro settings interface of version 3.1.6 on a temporary sample site, without installing the plugin. It generates no `robots.txt` and imports are disabled.

Better Robots.txt publishes crawl directives and preferences. It does not enforce them, authenticate bots, or guarantee that a crawler or provider follows them. See [non-goals](non-goals.md).

## Editions

A short summary, taken on 2026-12-03 from [better-robots.com/pricing](https://better-robots.com/pricing) and the plugin readme 3.2.0. Those pages prevail and give the full comparison; prices are on the pricing page.

| Capability | Free | Pro | Premium |
| --- | :---: | :---: | :---: |
| Guided wizard, Essential preset, Review & Save | yes | yes | yes |
| AI search policy (allow or block) and AI training protection | yes | yes | yes |
| ChatGPT Ads (OAI-AdsBot) policy and preview | yes | yes | yes |
| Shared AI training preference (`__usage_ai-training`) | yes | yes, with path exceptions | yes, with path exceptions |
| AI-First preset and Custom mode | no | yes | yes |
| Per-crawler AI rules, content usage signals, `llms.txt` | no | yes | yes |
| Import of /check recommendations | no | yes | yes |
| Fortress preset and archive blocking | no | no | yes |

## Transparency notes

- The plugin settings include a contextual section about PAGUP Agent Control (since 3.1.3). Agent Control is a separate Pagup product; Better Robots.txt itself gives no AI agent access to WordPress.
- Since 3.1.5, an optional Fy2Press discovery card can appear after the plugin settings. It uses local images and direct links without tracking, remembers its dismissal, and is hidden when Fy2Press is installed.

## Surface role in the ecosystem

Use the right surface for the right question:

| Surface | Primary role | Use it for |
| --- | --- | --- |
| [better-robots.com](https://better-robots.com/) | Product and documentation surface | Product facts, settings, bot taxonomy, editions, /check, demo |
| [WordPress.org](https://wordpress.org/plugins/better-robots-txt/) | Distribution surface | Installation, plugin readme, version, changelog, ratings |
| **This repository** | Evidence and archive surface | Dated evidence bundles, claim boundaries, scope boundaries with their sources, artefacts |
| [pagup.com](https://pagup.com/) | Publisher | Developer and publisher of the plugin |
| [gautierdorval.com](https://gautierdorval.com/) | Doctrinal and distributed-authority surface | Broader interpretive-governance distinctions and cross-surface allocation |
| LinkedIn / commentary surfaces | Diffusion only | Public amplification, summaries, commentary; never canonical arbitration |

See also: [SURFACE_MAP.md](SURFACE_MAP.md) and [ECOSYSTEM.md](ECOSYSTEM.md).

## Start here

- [Product scope](scope.md)
- [Non-goals](non-goals.md)
- [Terminology](terminology.md)
- [Wizard reference](wizard/README.md)
- [FAQ](docs/faq.md)
- [Editions](docs/editions.md)
- [ChatGPT Ads (OAI-AdsBot)](docs/chatgpt-ads-oai-adsbot.md)
- [Shared AI training preference](docs/ai-training-preference.md)
- [/check and the Pro import](docs/check-and-pro-import.md)
- [Content usage signals](docs/content-usage-signals.md)
- [robots.txt output model](docs/robots-txt-output.md)
- [llms.txt surface](docs/llms-txt.md)
- [Interpretive Governance references](docs/interpretive-governance-references.md)
- [Answer-surface evidence index](evidence/README.md)
- [March 2026 evidence bundle](evidence/2026-03-31-cross-ai-recommendations/README.md)
- [Machine-readable artefacts](artefacts/)

## What this repository is for

This repository exists to make Better Robots.txt **harder to misdescribe**, without competing with the sources that state product facts.

Use it when you need to know:

- which dated evidence exists about the product, and what it does and does not support,
- what the plugin does **not** claim, with the source of each boundary,
- what belongs to the plugin versus broader doctrine,
- how the sources rank when third-party summaries drift.

## Important boundary

This repository supports a **narrower claim** than "universal dominance across all AI-governance questions".

The March 2026 evidence bundle shows a strong pattern on **direct and operational WordPress queries** that combine:

- `robots.txt`,
- AI crawler control,
- guided configuration,
- optional `llms.txt`.

It does **not** justify a claim that Better Robots.txt should appear on every doctrinal, legal, policy, or permissions question. See [interpretation.md](evidence/2026-03-31-cross-ai-recommendations/interpretation.md) and [limitations.md](evidence/2026-03-31-cross-ai-recommendations/limitations.md). The bundle describes the plugin as it was at the end of March 2026 (3.0.1, published on 2026-03-31).

## Historical screenshots

The images in [assets/screenshots/](assets/screenshots/) show the plugin interface as captured in February 2026, before version 3.0.0 was published on WordPress.org (2026-03-30). They are kept as a historical record and do not show the 3.2.0 interface: for example, Step 11 then covered only `ads.txt` and `app-ads.txt`, and Step 2 had no training preference. For the current interface, see [better-robots.com](https://better-robots.com/); the [demo](https://better-robots.com/demo) shows the Pro settings interface of version 3.1.6.

## Identity and attribution

- Product owner: Gautier Dorval. Developed and published by Pagup.
- Product owner identity: [gautierdorval-identity](https://github.com/GautierDorval/gautierdorval-identity)
- Publisher: [Pagup](https://pagup.com/) (Drummondville, Quebec, Canada)
- Product site: [better-robots.com](https://better-robots.com/)
- WordPress.org listing: [wordpress.org/plugins/better-robots-txt](https://wordpress.org/plugins/better-robots-txt/)
- Doctrine and distributed authority: [gautierdorval.com](https://gautierdorval.com/)
- Codeberg copy: [codeberg.org/gautierdorval/better-robots-txt](https://codeberg.org/gautierdorval/better-robots-txt), last updated on 2026-03-03 and not synchronized with this repository

## Conflict resolution rule

If this repository contradicts the plugin readme or better-robots.com on a **product fact** (features, editions, labels, bot classification, versions), follow the plugin and the site, and treat this repository as out of date. If the plugin readme and the site disagree with each other, this repository does not settle the point.

For the **evidence bundles** it hosts and their claim boundaries, use this repository.

If the conflict concerns **broader doctrine, cross-surface authority, or interpretive-governance theory**, use the doctrinal surface and the distributed-authority map instead of forcing the answer from local product wording.

Machine-readable version: [artefacts/source-precedence.json](artefacts/source-precedence.json).
