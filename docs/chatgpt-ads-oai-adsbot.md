# ChatGPT Ads (OAI-AdsBot)

Short reference for plugin 3.2.0. For details and troubleshooting, better-robots.com prevails:

- [ChatGPT Ads access guide](https://better-robots.com/chatgpt-ads-robots-txt)
- [OAI-AdsBot checker](https://better-robots.com/oai-adsbot-checker)
- [Troubleshoot an inaccessible landing page](https://better-robots.com/chatgpt-ads-website-unavailable)

## What OAI-AdsBot is

OAI-AdsBot is the OpenAI crawler that reviews the landing pages submitted as ads on ChatGPT. In [bot-registry.json](https://better-robots.com/bot-registry.json) it belongs to the advertising crawlers category, apart from training, search and user-triggered fetchers.

## In the plugin

Since 3.1.8, a dedicated policy in [Step 11 (Ads & Revenue)](../wizard/steps/11-ads-revenue.md), with a preview of the generated rules, in **every edition: Free, Pro and Premium**.

- **Follow existing rules**: adds no OAI-AdsBot rule; the general rules or your custom rules decide. This does not mean that crawling is allowed.
- **Allow public pages, respecting site exclusions**: an OAI-AdsBot group that copies your general rules, so a page excluded for all crawlers stays excluded and a site closed with `Disallow: /` stays closed. It never adds a blanket `Allow: /`.
- **Disallow OAI-AdsBot crawling**: `User-agent: OAI-AdsBot` with `Disallow: /`.

Existing policies are preserved during upgrades: a missing setting means "Follow existing rules", and nothing is written until you choose.

The advertising choice is separate from the GPTBot training choice and from OAI-SearchBot. OpenAI's ads documentation asks advertisers not to block OAI-AdsBot or OAI-SearchBot; the plugin points to both settings.

Saving or importing stops when custom rules contradict the selected policy, and the rules to adjust are listed. Review & Save shows a ChatGPT Ads status and the changes since the last save.

In Pro and Premium, OAI-AdsBot recommendations from /check files that require 3.1.8 are applied to this dedicated setting when imported. See [/check and the Pro import](check-and-pro-import.md).

## Limits

- Better Robots.txt publishes crawl directives. It does not manage campaigns, verify OpenAI's access, or grant ad approval.
- Your hosting, firewall or CDN must also accept the requests. An Allow rule does not fix an HTTP 403 response by itself.
- A diagnostic request using a crawler's User-Agent string does not verify the identity or access of OpenAI's actual crawler.
- Better Robots.txt is developed by Pagup and is not affiliated with or endorsed by OpenAI.
- `ads.txt` and `app-ads.txt` are a different matter: they declare which ad networks may sell your ad space.
