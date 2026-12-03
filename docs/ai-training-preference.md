# Shared AI training preference (`__usage_ai-training`)

Short reference for plugin 3.2.0. The [guide on better-robots.com](https://better-robots.com/ai-training-preference-signal) and the `policy_tokens` entry of [bot-registry.json](https://better-robots.com/bot-registry.json) prevail and carry the dated provider statements.

## What it is

`__usage_ai-training` is a `robots.txt` policy token defined by an individual IETF Internet-Draft (draft-kelley-aipref-training-preference-signal-01) that is still under discussion. A group naming it expresses, path by path, a preference against (disallowed path) or in favour of (allowed path) the use of content to train generative AI models.

- It is not a crawler: no request carries it, and it never appears in server logs.
- The `User-agent: *` group never applies to it.
- It is not a crawl directive and blocks no access.

## In the plugin

Since 3.2.0, in [Step 2](../wizard/steps/02-ai-llm-governance.md), in every edition (Free, Pro and Premium):

- **Do not express a preference** (default): no managed group. Existing sites declare nothing new until an administrator chooses, presets keep the choice, and the generated file is unchanged until then.
- **Express a refusal**: a dedicated group with `Disallow: /`.
- **Express a favourable preference**: a dedicated group with `Allow: /`.

Pro and Premium add **path exceptions**, as path prefixes such as `/press-kit/` (without `*` or `$`). Exceptions saved with Pro are kept after a downgrade and can be removed.

The managed group is written at the top of the generated `robots.txt`. For a refusal, the lines read (from bot-registry.json, registry 1.1.0, updated 2026-11-30):

```txt
# AI training preference (shared signal): against use for training generative AI models
# Managed by Better Robots.txt: shared AI training preference
User-agent: __usage_ai-training
Disallow: /
```

The choice does not change AI Training Protection, AI search, ChatGPT Ads (OAI-AdsBot), content signals, or per-crawler choices such as GPTBot or Google-Extended.

## Refusals and checks

- With a choice, the managed group is the token's only source. While custom rules, a custom crawler list or another setting also declare the token, they are listed and nothing is saved, restored or imported until you remove them or choose "Do not express a preference".
- Resolving a conflict never deletes your custom rules.
- The **Generated result** panel describes the generated file, not the file your site serves. A manual `robots.txt`, site visibility settings or server rules can differ; check the served file from outside with [/check](https://better-robots.com/check).
- Review & Save shows the training preference next to the ChatGPT Ads summary.

## Limits

- A preference does not block access, is not a licence, and does not guarantee that a provider applies it.
- According to the plugin readme 3.2.0, Google and OpenAI have announced support (Google for early 2027); neither is confirmed yet.
- `ai-train` in the `Content-signal` line is a separate mechanism; no precedence between the two is defined. See [content usage signals](content-usage-signals.md).
