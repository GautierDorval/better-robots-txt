# Step 6: Global settings

Goal: configure global output behaviour and baseline rules ("File mode, sitemaps, and footer signature").

Robots.txt type:
- Virtual (WordPress-generated): no physical file needed. Every edition.
- Physical File (Pro & Premium): creates an actual `robots.txt` in the web root. Since plugin 3.1.8, saving in physical-file mode no longer overwrites a manually managed `robots.txt` file. Since 3.2.0, the save dialog says when visitors receive another `robots.txt` from the site root, and which file is served.

Sitemap:
- Sitemap URL field (manual URLs stay available in Free).
- Auto-detect sitemap (Yoast, Rank Math, AIOSEO, etc.): Pro & Premium.

Footer signature:
- Optional custom comment appended at the end of robots.txt.

AI Governance Links:
- Checkbox "Declare Interpretive Governance references in the site header": "Adds optional link relations in the HTML header pointing to the site crawl policy and the Interpretive Governance reference (SSA-E) used by Better Robots.txt."
- When enabled, the plugin adds three link elements to the HTML `<head>` (the site's `robots.txt`, the site's `/.well-known/ai-governance.json`, and a `rel="help"` link to https://interpretive-governance.org/) and serves a local `/.well-known/ai-governance.json` pointer.
- Earlier documentation called this option "AI Governance (SSA)". Details: [Interpretive Governance references](../../docs/interpretive-governance-references.md).

Core WordPress Protection ("Control access to sensitive WordPress directories and files"), one switch each:
- Block WP Admin: `/wp-admin/`
- Block WP Includes: `/wp-includes/`
- Block Readme & License: `/readme.html`, `/license.txt`
- Block XML-RPC: `/xmlrpc.php`
- Block Login Pages: `/wp-login.php`, `/wp-register.php`
- Block Attachments: `*?attachment_id=`
- Block Disclaimer: `*/disclaimer/*`

Output impact:
- Affects baseline `Allow`/`Disallow` rules, the `Sitemap` lines, and whether output is virtual or physical.
- The header links and the governance pointer are HTML and JSON outputs, not `robots.txt` rules.
