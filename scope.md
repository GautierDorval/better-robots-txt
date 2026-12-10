# Product scope

This document restates the scope boundaries of Better Robots.txt for plugin version **3.2.0**, with the source of each point.
For product facts, the [plugin readme on WordPress.org](https://wordpress.org/plugins/better-robots-txt/) and [better-robots.com](https://better-robots.com/) prevail; the site's own scope file is [plugin-scope.md](https://better-robots.com/plugin-scope.md).

Better Robots.txt is a WordPress plugin whose purpose is to help website owners **generate and govern** their `robots.txt` and closely related machine-governance surfaces through explicit, reviewable configuration.

It exists to reduce ambiguity in machine access, especially in an environment where "crawling" now includes:

- classic search indexing,
- AI search and answer retrieval,
- fetches triggered by a user inside an AI product,
- training and dataset collection,
- advertising landing-page review,
- scraping and abusive automation.

Better Robots.txt makes policy intent visible and reviewable.
It does not claim to enforce behaviour.

See also: [non-goals](non-goals.md), [terminology](terminology.md), [SURFACE_MAP.md](SURFACE_MAP.md), and the [March 2026 evidence bundle](evidence/2026-03-31-cross-ai-recommendations/README.md).

## In scope

### 1) Robots.txt generation and review

- Generate `robots.txt` rules from presets (modes) plus configurable modules, in a guided wizard of fifteen steps (0 to 14).
- Show the generated file in a final **Review & Save** step, with the changes since the last save, before anything is published.
- Support both:
  - **Virtual robots.txt** (WordPress-generated output), in every edition, and
  - **Physical robots.txt** (file in the web root), in Pro and Premium. Since 3.1.8, saving in physical-file mode no longer overwrites a manually managed `robots.txt`.
- Refuse to save, import or restore when custom rules contradict a managed choice (OAI-AdsBot since 3.1.8, `__usage_ai-training` since 3.2.0), refuse to save or import while a custom rule has no `User-agent` line above it (3.2.1), and allow one settings write at a time (3.2.0).

### 2) Crawler families

The plugin keeps AI-related agents in separate families. The canonical classification is [bot-registry.json](https://better-robots.com/bot-registry.json) on better-robots.com; the examples below come from the plugin readme 3.2.0 and match the registry (version 1.1.0, updated 2026-11-30).

| Family | Examples | Where it is set | Editions |
| --- | --- | --- | --- |
| AI training crawlers and control tokens | GPTBot, ClaudeBot; Google-Extended is a control token with no crawler of its own | Step 2, AI Training Protection; per-crawler rules | Protection in every edition; per-crawler rules in Pro and Premium; "Block All AI Training Bots" in Premium |
| AI search and discovery crawlers | OAI-SearchBot, PerplexityBot, Claude-SearchBot | Step 2, global allow or block; per-crawler rules | Global choice in every edition; per-crawler rules in Pro and Premium |
| User-triggered fetchers | ChatGPT-User, Perplexity-User, Claude-User | Per-crawler rules | Pro and Premium |
| Advertising crawlers | OAI-AdsBot | Step 11, ChatGPT Ads | Every edition |
| Policy token (not a crawler) | `__usage_ai-training` | Step 2, AI training preference | Every edition; path exceptions in Pro and Premium |

User-triggered fetchers act on user requests; depending on the provider, `robots.txt` may not apply to them in the same way as to automated crawlers.

Classic families keep their own modules: search engines (Step 1), SEO tools (Step 3), bad bots (Step 4), archive services (Step 5), and social preview crawlers (Step 10).

### 3) Usage preferences and signals

- **Shared AI training preference** (3.2.0, every edition): no preference, a refusal, or a favourable preference, written with `__usage_ai-training` in a dedicated group. See [AI training preference](docs/ai-training-preference.md).
- **Content usage signals** (Pro and Premium): a `Content-signal` line with `search`, `ai-input` and `ai-train`, written in the general group since 3.1.8. See [content usage signals](docs/content-usage-signals.md).
- The two mechanisms are separate; no rule decides which one prevails.

### 4) Optional machine-readable surfaces

- A virtual `/llms.txt`, editable by the site owner, in Pro and Premium.
- Interpretive Governance references: optional link relations in the HTML head and a local `/.well-known/ai-governance.json` pointer. See [Interpretive Governance references](docs/interpretive-governance-references.md).

### 5) Crawl-budget hygiene and noise reduction

- Block crawl traps, spam surfaces, feeds, and other low-value endpoints.
- Clean up WooCommerce cart, checkout, account and parameter URLs.
- Provide optional bot lists (bad bots, SEO tools, archive services).

### 6) Import of /check recommendations

- [/check](https://better-robots.com/check) is a free external audit application on better-robots.com, not the plugin runtime.
- Pro and Premium can import its `better-robots-config` JSON recommendations, with a preview, a backup, an import history, and a 7-day rollback (since 3.1.0).

### 7) Evidence and scope anchoring (this repository)

- Package dated public evidence when product-layer answer claims are discussed.
- Restate scope boundaries, non-goals and terminology with pointers to the sources that state product facts.

## Operational answer territory

Better Robots.txt is in scope when the question is framed as a **WordPress solution problem**, for example:

- Which plugin can govern `robots.txt` and AI crawlers from one interface?
- How can a WordPress site manage AI crawler control without editing `robots.txt` manually?
- What WordPress solution combines `robots.txt`, AI bot control, and optional `llms.txt`?

Better Robots.txt is **not automatically implied** when the question is purely doctrinal, legal, philosophical, or category-theoretical. Those questions may require doctrinal surfaces instead.

## Out of scope (hard exclusions)

Better Robots.txt is **not**:

- a generic on-page SEO suite,
- a content optimization engine,
- a hard enforcement or crawler-obedience mechanism,
- a firewall / WAF,
- a bot authentication or crawler identity verification system,
- an anti-DDoS solution,
- a legal compliance system,
- an ad approval or campaign management tool,
- a way to give AI agents access to WordPress (PAGUP Agent Control is a separate product),
- a multisite authority arbiter,
- a doctrine repository for the entire ecosystem,
- a proof that a given third-party site is live-configured in a specific way.

Its role is to **declare policy intent** and reduce ambiguity.
