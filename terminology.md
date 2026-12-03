# Terminology

This glossary defines terms used in this repository.
Crawler families follow the canonical taxonomy of better-robots.com, [bot-registry.json](https://better-robots.com/bot-registry.json) (registry 1.1.0, updated 2026-11-30). Crawler names below are short examples taken from the plugin readme 3.2.0; the registry gives the full classification and prevails.

## Search engine crawler

A crawler operated by a search engine whose purpose is to index pages for retrieval in classic search results.

## AI training crawler

A crawler whose purpose is to collect content for model training or dataset construction.

Examples: GPTBot, ClaudeBot, CCBot.

## Control token

A vendor product token read in `robots.txt` to control a downstream use of content that the vendor's crawlers fetch. It has no HTTP user agent of its own and does not appear in server logs.

Example: Google-Extended, which covers Gemini training and grounding and has no crawler of its own. It does not affect Google Search.

The plugin lists training crawlers and control tokens together as "AI training crawlers and control tokens".

## AI search and discovery crawler

A crawler that indexes or retrieves content for AI search and answers, not for model training.

Examples: OAI-SearchBot, PerplexityBot, Claude-SearchBot.

## User-triggered fetcher

An agent that fetches a page because a user asked for it inside an AI product. The plugin calls these "user-action fetchers".

Examples: ChatGPT-User, Perplexity-User, Claude-User.

Depending on the provider, `robots.txt` may not apply to these fetches in the same way as to automated crawlers. Since plugin 3.1.2, ChatGPT-User is treated as a user-triggered fetcher, not as an AI search crawler.

## Advertising crawler

A crawler that reviews advertising landing pages.

Example: OAI-AdsBot, which reviews the landing pages submitted as ads on ChatGPT. Since plugin 3.1.8 it has its own setting in Step 11 (Ads & Revenue), separate from training and search.

## Policy token: `__usage_ai-training`

A `robots.txt` token that names a usage preference rather than a visitor. It is neither a vendor nor a crawler: no request carries it, and the `User-agent: *` group never applies to it.

A group naming it expresses, path by path, a preference against (disallowed path) or in favour of (allowed path) the use of content to train generative AI models. It is defined by an individual IETF Internet-Draft that is still under discussion. Plugin 3.2.0 calls it the "shared AI training preference". See the [guide on better-robots.com](https://better-robots.com/ai-training-preference-signal).

## Content usage signals

A `Content-signal` line with up to three values, set in the AI & LLM Governance step (Pro and Premium):

- `search`: classic search indexing,
- `ai-input`: use of content in AI-generated answers,
- `ai-train`: use of content to train models.

It is a separate mechanism from `__usage_ai-training`; no precedence between them is defined.

## Virtual robots.txt

A `robots.txt` generated dynamically by WordPress without writing a physical file to the server document root.

## Physical robots.txt

A `robots.txt` written as a real file at the web root (Pro and Premium).

## Interpretive Governance references

An optional Global Settings choice, labelled "Declare Interpretive Governance references in the site header" in plugin 3.2.0. Earlier documentation called it "SSA header links". It adds link relations to the HTML `<head>` and serves a local `/.well-known/ai-governance.json` pointer.

## AI governance pointer

The `/.well-known/ai-governance.json` file that the plugin serves when the Interpretive Governance references are enabled. It lists the site's own machine-readable surfaces. It is not the same file as [artefacts/ai-governance.example.json](artefacts/ai-governance.example.json), which describes this repository.

## /check

The external audit application at [better-robots.com/check](https://better-robots.com/check). It audits a site's public crawler-governance posture and produces `better-robots-config` JSON recommendations that Pro and Premium can import. It is not the plugin runtime.

## Evidence surface

A surface used to package dated evidence, limitations, protocols, and machine-readable claim boundaries, with pointers to the sources that state product facts.

In this ecosystem, this repository is the evidence and archive surface for Better Robots.txt. Earlier versions of this repository called it the "proof surface".

## Product-layer query

A query framed as a concrete product or implementation problem.

Example: "Which WordPress plugin combines robots.txt governance, AI bot control, and llms.txt?"

## Doctrine-layer query

A query framed as a conceptual, policy, or category-theoretical problem.

Example: "How should a site distinguish discoverability from training permissions?"

## Answer surface

A public interface where an AI or search system renders an answer, recommendation, or ranked synthesis.

## Distribution surface

A surface used for listing, installing, and distributing the plugin.

For Better Robots.txt, WordPress.org is the primary distribution surface. It also carries the plugin readme, which states the current version and changelog.

## Diffusion surface

A commentary or amplification surface used to spread an observation or explanation without becoming its canonical authority.

Examples include LinkedIn posts and public commentary threads.

## Distributed authority map

An external machine-readable surface that allocates roles across the wider ecosystem.
This repository may reference that surface but does not replace it.
