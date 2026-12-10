# robots.txt output model

This document explains how Better Robots.txt structures the generated `robots.txt`, as of plugin 3.2.0.

## Generation principles

- **Transparency**: rules are generated from explicit settings.
- **Auditability**: users can review output before saving, with the changes since the last save.
- **Reversibility**: users can change presets and settings at any time.
- **Separation of concerns**: modules correspond to distinct policy areas (search visibility, AI governance, advertising, bad bots, spam traps, etc.).

## Output grouping

By default, rules are grouped by module, after a general `User-agent: *` group with the WordPress base rules. When content usage signals are enabled (Pro and Premium), their `Content-signal` line sits in that general group (see [content usage signals](content-usage-signals.md)).

The Advanced Settings screen includes a toggle:

- **Consolidate User-agents**  
  "Group all rules by User-agent instead of by module."

This improves readability when many user-agent blocks are present.

## Managed groups (plugin 3.1.8 and 3.2.0)

Two settings write dedicated groups that the plugin plans and checks on the final text, after consolidation:

- **Shared AI training preference** (3.2.0). With a refusal or a favourable preference, a dedicated, commented `User-agent: __usage_ai-training` group is written at the top of the generated text (`Disallow: /` or `Allow: /`, then any Pro path exceptions). With "Do not express a preference", nothing is added and the generated file is unchanged. See [AI training preference](ai-training-preference.md).
- **ChatGPT Ads (OAI-AdsBot)** (3.1.8). "Allow public pages" writes an OAI-AdsBot group that copies the general rules and never adds a blanket `Allow: /`; "Disallow" writes `Disallow: /` for OAI-AdsBot; "Follow existing rules" writes nothing. This group may be written above the training preference group. See [ChatGPT Ads (OAI-AdsBot)](chatgpt-ads-oai-adsbot.md).

## Refusals before any write

Saving, importing and restoring stop before any write when:

- custom rules contradict the selected OAI-AdsBot policy, or cannot be read with certainty for OAI-AdsBot (3.1.8),
- `__usage_ai-training` is also declared outside the managed group (custom rules, a custom crawler list or another setting), the rules cannot be read with certainty for the token, or path exceptions are not valid next to a choice (3.2.0),
- a custom rule has no `User-agent` line above it, so it would join whichever group comes last (3.2.1). This one stops saving, importing and the "Allow AI search now" answer of the AI search notice; restoring an import is not refused, since it puts back what was stored, and the next save is.

The rules to adjust are listed. Resolving a conflict never deletes your custom rules.

One change of the `robots.txt` settings runs at a time (3.2.0): a save, an import or a restore that meets another one in progress changes nothing and asks you to try again. The lock is an empty file in the uploads directory, `.better-robots-txt-write.lock`, left in place at uninstall.

## Custom rules

The Advanced Settings screen contains a **Custom Rules** box.

- Custom rules are appended **after all generated rules**.
- Each rule needs a `User-agent` line above it. Without one, it joins whichever group comes last: the general group, or the group of one named crawler. Since 3.2.1, Step 13 names such lines and the group they would join, and one click writes `User-agent: *` above them.
- A crawler named in a group reads only the groups that name it, so rules written for `User-agent: *` alone do not reach it; Step 13 names those crawlers (3.2.1).
- This supports expert fine-tuning without needing to fork a preset.

## Crawl-delay

The Advanced Settings screen provides a crawl-delay control in seconds (Pro and Premium).

- `0` = no crawl-delay directive.
- The UI suggests 5 to 10 seconds on high-traffic sites to reduce server load.
- Since 3.2.1, the `Crawl-delay` line is written at the end of the general group (`User-agent: *`), as the content signal is since 3.1.8. Before, it came after the last group and applied to whichever group that was.

## Signature

The generated file includes comment lines that name Better Robots.txt and the Interpretive Governance reference (https://interpretive-governance.org/). An optional footer signature (Global Settings) can add a custom comment at the end of the generated rules.

## What is served

The generated file is not always the file your site serves. A manually managed `robots.txt` at the site root, a physical file that could not be written, or WordPress's own file when search engines are discouraged can take precedence. Since 3.2.0, the save dialog says which file is served. Check the served file from outside, for example with [/check](https://better-robots.com/check).

## See also

- [Wizard reference](../wizard/README.md)
- [Product page on better-robots.com](https://better-robots.com/wordpress-plugin-ai-crawlers-robots-llms)
- [March 2026 evidence bundle](../evidence/2026-03-31-cross-ai-recommendations/README.md)
