# llms.txt (virtual file)

Better Robots.txt can expose a virtual `llms.txt` file at:

- `https://your-site.com/llms.txt`

This is presented in the UI as an optional feature ([Step 12](../wizard/steps/12-llms-txt-file.md)).

**Editions: Pro and Premium** (plugin 3.2.0). In Free, the step shows that the feature belongs to the paid editions. See [editions](editions.md).

## Purpose

The intent of `llms.txt` is to provide AI/LLM systems with a dedicated, structured surface that can include:

- what the site is about,
- usage guidelines,
- restrictions,
- contact information,
- attribution expectations.

The UI describes this as an "emerging standard".

## Editing model

- The wizard provides an editable content field.
- Markdown formatting is supported (as indicated in the UI).

When the Interpretive Governance references are enabled, the site's `/.well-known/ai-governance.json` pointer lists the `llms.txt` file once it is enabled and has content. See [Interpretive Governance references](interpretive-governance-references.md).

## Important limitation

`llms.txt` is a communication surface.
It does not guarantee compliance by AI systems.

## See also

- [Content usage signals](content-usage-signals.md)
- [better-robots.com guide on WordPress + llms.txt](https://better-robots.com/wordpress-plugin-ai-crawlers-robots-llms)
- [Product-layer bridge page](https://better-robots.com/ai-discoverability-vs-ai-training-wordpress)
