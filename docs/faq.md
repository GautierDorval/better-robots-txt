# FAQ

Answers about product behaviour restate the plugin readme 3.2.0 and better-robots.com, which prevail. Links point to the site for details.

## Why is the final “Review & Save” step a preview?

The Review & Save step is designed as a **validation surface**:

- novices get reassurance (“this is what will happen”),
- experts can verify the full output, and the changes since the last save, before saving.

Fine-tuning is performed in the Advanced Settings step via:

- Consolidate user-agents,
- Crawl-delay,
- Custom Rules (append).

## Can I fully override a preset?

Presets are designed to provide safe defaults.
Expert customization is available through modules and custom rules (edition-dependent).

## Does blocking AI training guarantee my content will not be used?

No.

Better Robots.txt can express explicit intent, but crawlers may ignore it.
Enforcement depends on the crawler and the environment.

## What is the shared AI training preference (`__usage_ai-training`)?

A `robots.txt` policy token proposed in an individual IETF Internet-Draft that is still under discussion. A group naming it says, path by path, whether you are against or in favour of the use of your content to train generative AI models. It is not a crawler, the `User-agent: *` group does not apply to it, and it does not block access.

Plugin 3.2.0 offers it in Step 2, in every edition; path exceptions need Pro or Premium. See [AI training preference](ai-training-preference.md).

## Does the training preference change AI search, ChatGPT Ads or GPTBot?

No. The plugin adds a separate `__usage_ai-training` group and leaves AI search, OAI-AdsBot, content-signal and per-crawler settings as they are. Providers decide how they combine the shared preference with their own controls; according to the plugin readme, Google and OpenAI have announced support, and neither is confirmed yet.

## What is OAI-AdsBot, and is its control free?

OAI-AdsBot is the OpenAI crawler that reviews the landing pages submitted as ads on ChatGPT. Since plugin 3.1.8, Better Robots.txt has a dedicated setting for it in Step 11 (Ads & Revenue), with a preview of the generated rules, in every edition: Free, Pro and Premium. See [ChatGPT Ads (OAI-AdsBot)](chatgpt-ads-oai-adsbot.md).

## Does Better Robots.txt guarantee ad approval, or is it an OpenAI product?

No to both. The plugin manages crawl policy; ad review, account eligibility and delivery are decided outside the plugin. Better Robots.txt is developed by Pagup and is not affiliated with or endorsed by OpenAI.

## How is ChatGPT-User classified?

As a user-triggered fetcher. Since plugin 3.1.2, ChatGPT-User is treated as a user-triggered fetcher (a "user-action fetcher" in the plugin), like Perplexity-User and Claude-User. The AI search and discovery crawlers include OAI-SearchBot, PerplexityBot and Claude-SearchBot. Google-Extended is a control token, not a crawler. The classification is published in [bot-registry.json](https://better-robots.com/bot-registry.json); see also the [terminology](../terminology.md).

## Can I use Claude Code or Codex with my WordPress site through this plugin?

No. Better Robots.txt does not grant AI agents access to WordPress. PAGUP Agent Control is a separate Pagup product for that layer; Better Robots.txt continues to control public crawler directives. The plugin settings include a contextual section about Agent Control since 3.1.3.

## Is /check the same thing as the plugin?

No. [/check](https://better-robots.com/check) is a free external audit application on better-robots.com. It can produce recommendation files that Pro and Premium can import into the plugin, but it is not the plugin runtime, and a /check report does not prove that the plugin is installed on the audited site. See [/check and the Pro import](check-and-pro-import.md).

## Which plugin version does this repository document?

Plugin 3.2.0, published on 2026-12-01. The plugin readme on [WordPress.org](https://wordpress.org/plugins/better-robots-txt/) states the current version and changelog and prevails over this repository.

## Do the screenshots in this repository show the current interface?

No. The images in `assets/screenshots/` show the plugin interface as captured in February 2026, before version 3.0.0 was published on WordPress.org (2026-03-30). They are a historical record. For the current interface, see [better-robots.com](https://better-robots.com/); the [demo](https://better-robots.com/demo) shows the Pro settings interface of version 3.1.6.

## Does this repository define the wider ecosystem?

No.

This repository holds evidence and scope boundaries for Better Robots.txt itself; product facts come from the plugin readme and better-robots.com.
For wider ecosystem routing or role allocation, use the distributed-authority surface and the dedicated doctrinal surface.

## Where is the March 2026 answer-surface evidence?

See the [evidence index](../evidence/README.md) and the dedicated [March 2026 bundle](../evidence/2026-03-31-cross-ai-recommendations/README.md).

## What kind of claim does that evidence support?

A narrower one:
Better Robots.txt appeared strongly on direct and operational WordPress queries aligned with `robots.txt`, AI crawler control, and optional `llms.txt`.
It does **not** prove that the plugin should appear on every doctrinal or policy question.
