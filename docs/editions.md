# Editions

Short reference for plugin 3.2.0. The full comparison and the prices are on [better-robots.com/pricing](https://better-robots.com/pricing); the plugin readme on [WordPress.org](https://wordpress.org/plugins/better-robots-txt/) states availability for each release. Both prevail over this page. A summary table is in the [README](../README.md#editions).

## The three editions (plugin readme 3.2.0)

- **Free**: the guided setup, the Essential preset, core crawl control features, and the final Review & Save workflow.
- **Pro**: more advanced governance and protection modules, including additional AI, crawler, and cleanup controls.
- **Premium**: the most restrictive and advanced protection options, including the Fortress preset and additional high-control modules.

The Free edition is downloaded from WordPress.org. Pro and Premium are paid licences sold through the Freemius checkout links on the pricing page.

## In every edition

- The ChatGPT Ads (OAI-AdsBot) policy control and its generated-rule preview (since 3.1.8). See [ChatGPT Ads (OAI-AdsBot)](chatgpt-ads-oai-adsbot.md).
- The shared AI training preference (since 3.2.0); its path exceptions need Pro or Premium. See [AI training preference](ai-training-preference.md).
- A global allow or block policy for AI search and discovery crawlers, with AI training crawlers kept separate (since 3.1.2).
- `ads.txt` and `app-ads.txt` allowance (the 3.1.8 changelog states they are part of the free edition).

## Edition markers in the wizard

The interface marks options as Free, Pro, Premium, or Pro & Premium. Each page of the [wizard reference](../wizard/README.md) repeats those markers for its step.

## After a change of edition

- According to the pricing page, when a paid licence expires the plugin continues working, but paid-only features and updates are no longer available.
- Training-preference path exceptions saved with Pro are kept after a downgrade and can be removed; adding or editing them needs Pro (3.2.0).

## Licence of the plugin

The plugin is distributed under GPLv2 or later (plugin readme). That licence is separate from the licence of this repository; see [LICENSE.md](../LICENSE.md).
