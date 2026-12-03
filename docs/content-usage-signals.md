# Content usage signals (Content-signal)

Better Robots.txt can write an AI content usage signal line in the generated `robots.txt`. The plugin labels the option "Content Usage Signals (Cloudflare-compatible)": "Modern syntax for declaring AI content usage policies. Works with or without Cloudflare."

**Editions: Pro and Premium** (plugin 3.2.0; the switch is disabled in Free). See [editions](editions.md).

These signals are designed to reduce ambiguity around how your content may be used by machine systems.

## Signals exposed in the UI

The AI & LLM Governance step ([Step 2](../wizard/steps/02-ai-llm-governance.md)) exposes three independent policy dimensions:

- `search`  
  Classic search indexing.

- `ai-input`  
  "Allow Usage in Search Answers": use of your content to generate direct answers, such as Google AI Overviews.

- `ai-train`  
  "Allow Usage for Training": use of your content to train future models.

Each value is Yes, No or Not Set. A value left Not Set is not written.

## Where the line is written

Since plugin 3.1.8, the line is written inside the general `User-agent: *` group, right after its `User-agent` line, for example:

```txt
User-agent: *
Content-signal: search=yes,ai-input=yes,ai-train=no
```

Before 3.1.8, the signal sat in a separate `User-agent: *` group that held no rule, and strict `robots.txt` parsers merged it with the next crawler group (plugin changelog 3.1.8).

## Relation to the shared AI training preference

`ai-train` and the shared AI training preference (`__usage_ai-training`, since 3.2.0) are separate mechanisms. Both are kept when both are set, and no rule decides which one prevails; the plugin shows a difference between them as a point to review. See [AI training preference](ai-training-preference.md).

## Important limitation

These signals are **policy intent**, not enforcement.

Even when written correctly, crawlers may ignore them. Better Robots.txt does not claim compliance guarantees.

## Cloudflare managed robots.txt note

The step includes the checkbox "I use Cloudflare Managed robots.txt - preview only, do not output to file".

When it is checked, the plugin does not write the `Content-signal` line; treat the setting as a policy preview rather than file output.

## See also

- [llms.txt](llms-txt.md)
- [Interpretive Governance references](interpretive-governance-references.md)
- [Content-Signal and robots.txt on better-robots.com](https://better-robots.com/content-signal-robots-txt)
- [Product-layer bridge page on better-robots.com](https://better-robots.com/ai-discoverability-vs-ai-training-wordpress)
- [Doctrinal surface](https://gautierdorval.com/)
