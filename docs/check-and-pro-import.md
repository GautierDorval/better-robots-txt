# /check and the Pro import

Short reference for plugin 3.2.0. better-robots.com prevails for /check: see [/check](https://better-robots.com/check), its [machine manifest](https://better-robots.com/check/ai-manifest.json), [what /check does](https://better-robots.com/what-better-robots-check-does), and [plugin vs /check](https://better-robots.com/plugin-vs-check-audit-tool).

## What /check is

/check is a free external audit application on better-robots.com. It audits a site's public crawler-governance posture and can generate `better-robots-config` JSON recommendations when WordPress is detected.

It is related to the plugin, but distinct (from [plugin-scope.md](https://better-robots.com/plugin-scope.md) and [ai-manifest.json](https://better-robots.com/ai-manifest.json)):

- /check is not the WordPress plugin runtime.
- The plugin is not the external audit result.
- A recommendation file is a recommendation contract, not raw plugin settings, and not proof that the plugin is installed or configured on the audited site.

## Importing recommendations into the plugin

The plugin's **Import** screen ("Apply audit recommendations") reads a `better-robots-config` JSON file from /check (up to 256 KB):

- It shows a recommendation summary (applied, skipped, and manual follow-ups) and a preview of the current and proposed `robots.txt`.
- It warns when the audit was generated for another domain.
- Applying the recommendations requires Pro (Premium included); Free can review them but not save them.
- Applying backs up the current settings and records the import history; a rollback to the pre-import settings stays available for 7 days (since 3.1.0).
- Since 3.1.8, OAI-AdsBot recommendations from files that require 3.1.8 go to the dedicated [ChatGPT Ads setting](chatgpt-ads-oai-adsbot.md).
- Since 3.2.0, imports and restores stop before any write when `__usage_ai-training` is also declared outside the managed group, cannot be read with certainty, or has invalid exceptions. See [AI training preference](ai-training-preference.md).

## Checking what a site serves

The plugin describes the `robots.txt` it generates. The file a site actually serves can differ (a manual file, site visibility settings, server or CDN rules), and the plugin points to /check to verify it from outside.
