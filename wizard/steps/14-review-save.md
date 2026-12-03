# Step 14: Review & Save

Goal: "Review your generated robots.txt file and publish your changes" (plugin 3.2.0).

UI elements:
- **Preview** panel (read-only), with a Refresh Preview button and a copy-to-clipboard icon.
- **Changes since the last save** (since 3.1.8): a line-by-line comparison with the number of lines added and removed. When the current file comes from the legacy format, the comparison is not shown and the full preview should be reviewed instead.
- **ChatGPT Ads (OAI-AdsBot)** summary (since 3.1.8): the saved choice, the choice to save, and its status (no rule added, a group will be published, or saving blocked), with a link to the Step 11 settings.
- **AI training preference (shared signal)** summary (since 3.2.0), next to the ChatGPT Ads summary: the saved choice, the choice to save, and its status (no line added, other settings declare the signal, a `__usage_ai-training` group will be generated, or saving blocked), with a link to Step 2.
- **Governance coverage** panel: reviews the local machine-readable surfaces of the current configuration (`robots.txt`, `llms.txt`, AI usage policy, AI governance pointer), with an Export JSON button. The plugin presents it as "an evidence panel, not a ranking or crawler-compliance claim".
- The primary action is saving the changes (global "Save Changes").

Save behaviour:
- Nothing is saved when the OAI-AdsBot choice or the AI training preference is contradicted by other rules, cannot be read with certainty, or is not valid; the dialog says why and links to the step concerned.
- When visitors receive another `robots.txt` from the site root (a manually managed file, or a physical file that could not be written or updated), the dialog says that the settings are saved and which file is served (fixed in 3.2.0).
- One change of the robots.txt settings at a time: a save, an import or a restore that meets another one in progress changes nothing and asks you to try again (3.2.0).

Output impact:
- This step is a validation surface; it does not change rules directly.
- Saving applies all configured settings to the output surfaces.
