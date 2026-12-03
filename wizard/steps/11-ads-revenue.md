# Step 11: Ads & revenue

Goal: "Control how advertising crawlers and ad networks reach your site: ChatGPT Ads landing pages and seller declaration files" (plugin 3.2.0).

In the interface captured in February 2026 (before version 3.0.0), this repository documented the step as "Revenue & monetization", covering only `ads.txt` and `app-ads.txt`.

## ChatGPT Ads (OAI-AdsBot)

Available in every edition (Free, Pro and Premium) since plugin 3.1.8. OAI-AdsBot is OpenAI's crawler that reviews the landing pages submitted as ads on ChatGPT. See [ChatGPT Ads (OAI-AdsBot)](../../docs/chatgpt-ads-oai-adsbot.md) and the [ChatGPT Ads access guide](https://better-robots.com/chatgpt-ads-robots-txt) on better-robots.com.

OAI-AdsBot policy (one choice):
- **Follow existing rules**: adds no OAI-AdsBot rule. Your custom rules or the general rules (`User-agent: *`) keep deciding. This does not mean that crawling is allowed. A missing setting, for example after an upgrade, means this choice.
- **Allow public pages, respecting site exclusions**: adds an OAI-AdsBot group that copies your general rules, so pages excluded for all crawlers stay excluded. It never adds a blanket `Allow: /`.
- **Disallow OAI-AdsBot crawling**: adds `User-agent: OAI-AdsBot` with `Disallow: /`. This is a robots.txt directive, not a firewall block.

Related notes on the screen:
- A pending notice until the choice is saved in Step 14.
- Related setting, OAI-SearchBot: OpenAI's ads documentation asks advertisers not to block OAI-AdsBot or OAI-SearchBot. This step never changes OAI-SearchBot; review it in [Step 2](02-ai-llm-governance.md).
- Training choice unchanged: GPTBot, OpenAI's training crawler, is a separate choice, and `ads.txt` files are not changed either.
- A legacy-format notice, when the site still uses the legacy robots.txt format: saving converts it to the current format.

Status panel, "Where things stand" (each line is a separate fact):
- Saved choice.
- Result in your robots.txt rules for a landing-page path, with the deciding rule and its line.
- File actually served: the virtual file, the physical file written by the plugin, a manually managed file at the site root (which takes precedence), or WordPress's own file when search engines are discouraged in Settings > Reading. The plugin does not download your public robots.txt.
- HTTP response to OAI-AdsBot: not measured. Access by OpenAI's crawler: not verified.

Conflicts:
- When custom rules (Step 13) or the custom AI crawlers list (Step 2) contradict the choice, or cannot be read with certainty for OAI-AdsBot, saving and importing stop and the rules to adjust are listed. Editing those lines, or choosing "Follow existing rules", resolves the conflict.

Limits:
- Better Robots.txt publishes crawl directives. It does not manage campaigns, verify OpenAI's access, or grant ad approval, and it is not affiliated with or endorsed by OpenAI.
- Your hosting, firewall or CDN must also accept the requests; an Allow rule does not fix an HTTP 403 by itself.

## Seller declaration files (ads.txt, app-ads.txt)

"These files declare which ad networks may sell your ad space. This is separate from ChatGPT Ads crawling."

- Allow verification file (`ads.txt`) (Recommended): ensures ad networks such as Google AdSense and Media.net can verify site ownership.
- Allow app verification file (`app-ads.txt`) (Free): required if you run in-app advertising.
- Both are part of the free edition (plugin 3.1.8 changelog).

## Output impact

- Adds or omits an OAI-AdsBot group according to the policy chosen.
- Adds `Allow` rules for the verification files.
