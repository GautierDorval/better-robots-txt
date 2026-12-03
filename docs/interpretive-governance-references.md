# Interpretive Governance references (header links and governance pointer)

The Global Settings step ([Step 6](../wizard/steps/06-global-settings.md)) includes an option labelled, in plugin 3.2.0:

- "AI Governance Links: Declare Interpretive Governance references in the site header"
- Description: "Adds optional link relations in the HTML header pointing to the site crawl policy and the Interpretive Governance reference (SSA-E) used by Better Robots.txt."

Earlier documentation in this repository called it "SSA header links" or "AI Governance (SSA)". The option is not tied to an edition in the 3.2.0 interface.

## What the plugin outputs when it is enabled

Three link elements in the HTML `<head>` of public pages (from the plugin code at 3.2.0):

- `rel="alternate"`, `type="text/plain"`: the site's `/robots.txt` ("Site crawl policy (robots.txt)"),
- `rel="alternate"`, `type="application/json"`: the site's `/.well-known/ai-governance.json` ("Site AI governance pointer"),
- `rel="help"`: https://interpretive-governance.org/ ("Interpretive Governance reference (SSA-E) for Better Robots.txt").

A local `/.well-known/ai-governance.json` pointer, served by the plugin. It is declarative only and lists the site's own surfaces:

- the site's `robots.txt`,
- in Pro and Premium, the site's `llms.txt` and AI usage policy, when they are enabled and have content,
- limitations stating that these files express the site owner's preferences, that crawler compliance depends on each crawler or AI system, and that the file does not guarantee ranking, indexing, citation, or crawler compliance.

The Review & Save step shows whether the pointer is enabled in its Governance coverage panel.

This pointer is a different file from [artefacts/ai-governance.example.json](../artefacts/ai-governance.example.json), which only describes this repository.

## Purpose

This feature exposes machine-first governance pointers in a predictable location so that:

- automated agents can discover the site's governance files more reliably,
- interpretation systems can reduce ambiguity about the site's policy surfaces.

## Important limitation

This feature is a discovery and signalling mechanism.
It does not enforce crawler behaviour.

## Boundary note

This repository documents the **product-layer feature**.
It does not claim to own the Interpretive Governance or SSA-E doctrine.
For broader doctrinal meaning, prefer the doctrinal surfaces.

## See also

- [Doctrinal surface](https://gautierdorval.com/)
- [Normative doctrine surface](https://interpretive-governance.org/)
- [SURFACE_MAP.md](../SURFACE_MAP.md)
