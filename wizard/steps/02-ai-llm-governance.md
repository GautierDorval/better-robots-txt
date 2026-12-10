# Step 2: AI & LLM governance

Goal: "Control how AI systems can use your content for training and search purposes" (plugin 3.2.0).

The step keeps AI-related agents in separate families: training crawlers and control tokens, AI search and discovery crawlers, and user-triggered fetchers. The advertising crawler OAI-AdsBot has its own setting in [Step 11](11-ads-revenue.md). The canonical classification is [bot-registry.json](https://better-robots.com/bot-registry.json); see also the [terminology](../../terminology.md).

## Controls in every edition

- **AI Training Protection** (switch, on by default): "Disallows AI crawlers and control tokens associated with model training, such as GPTBot, ClaudeBot, CCBot and the Google-Extended token." Google-Extended is a control token with no crawler of its own.
- **AI Search & Answer Engines** (choice; both options are marked Free):
  - Block All AI Search: disallows OAI-SearchBot, PerplexityBot, Claude-SearchBot, Applebot, Amazonbot, YouBot and PhindBot (named in the step since 3.2.1).
  - Allow AI Search Engines (marked Recommended): writes no rule against them, so they follow the general rules; training stays a separate choice (described this way since 3.2.1).
  - The choice applies to the AI search and discovery family, such as OAI-SearchBot, PerplexityBot and Claude-SearchBot. User-triggered fetchers such as ChatGPT-User are a separate family, set per crawler in Pro and Premium.
  - Since plugin 3.1.2, the default AI posture blocks AI training crawlers while allowing AI search and discovery crawlers, and the Free edition's choice is respected in preview, save and output.
- **AI training preference (shared signal)** (since 3.2.0, marked Free): one choice written with the shared policy token `__usage_ai-training` in the generated robots.txt:
  - Do not express a preference (default): no managed group is added.
  - Express a refusal: a dedicated group with `Disallow: /`.
  - Express a favourable preference: a dedicated group with `Allow: /`.
  - A details panel states the scope of the signal, that it is a policy token and not a crawler, and dated provider statements (Google and OpenAI: support announced, not confirmed).
  - A **Generated result** panel shows the lines added and the preference for the paths you examine, and lists declarations of the token outside the managed group. It describes the generated file, not the file your site serves; check that from outside with [/check](https://better-robots.com/check).
  - Saving is blocked while the token is also declared outside the managed group (custom rules, a custom crawler list or another setting) or the rules cannot be read with certainty for it. Resolving a conflict never deletes your custom rules.
  - The choice leaves AI Training Protection, AI search, ChatGPT Ads (OAI-AdsBot), content signals and per-crawler choices unchanged. A preference does not block access, is not a licence, and does not guarantee that a provider applies it.
  - See [AI training preference](../../docs/ai-training-preference.md).
- **ChatGPT Ads (OAI-AdsBot)** reminder: shows the current advertising choice, with an "Open in Step 11" button.

## Path exceptions (Pro and Premium)

- Give some paths the opposite preference, for example allow training on a press kit while refusing it elsewhere.
- An exception is a path prefix, such as `/press-kit/`, without `*` or `$`; the longest matching prefix wins. A path that covers the whole site is refused.
- Exceptions saved with Pro are kept after a downgrade and can be removed; adding or editing them needs Pro.

## Pro and Premium controls

- **Content Usage Signals (Cloudflare-compatible)** (switch): "Modern syntax for declaring AI content usage policies. Works with or without Cloudflare."
  - `search`: classic search indexing.
  - Allow Usage in Search Answers (`ai-input`).
  - Allow Usage for Training (`ai-train`).
  - Each value is Yes, No or Not Set.
  - Checkbox "I use Cloudflare Managed robots.txt - preview only, do not output to file".
  - See [content usage signals](../../docs/content-usage-signals.md).
- **Individual AI Bot Control**: per crawler, Use Global (`*`), Allow or Disallow. Training bots and search bots are listed separately.
- **Custom AI Crawlers** (textarea): custom User-Agent strings, one per line, for newer AI bots not yet in the list.
- A Stealth Bot Warning notes that some crawlers are reported to ignore robots.txt occasionally, and suggests WAF or server-level blocking for stronger enforcement.
- Free shows an upgrade notice for these controls.

## Premium control

- **Block All AI Training Bots (Premium Preset)**: "Disallows every known AI training crawler and control token, including GPTBot, ClaudeBot, CCBot, AI2Bot, Diffbot and the Google-Extended token."

## Output impact

- Adds `User-agent` groups with `Disallow` rules for the AI crawlers and tokens selected.
- When a training preference is expressed, adds a dedicated, commented `User-agent: __usage_ai-training` group at the top of the generated file. The OAI-AdsBot group of Step 11 may be written above it.
- When content usage signals are enabled (Pro and Premium) and Cloudflare managed mode is off, adds a `Content-signal` line inside the general `User-agent: *` group (since 3.1.8).
