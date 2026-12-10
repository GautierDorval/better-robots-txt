# Step 13: Advanced settings

Goal: provide expert-level output controls.

Controls:
- Crawl Delay (seconds) (Pro & Premium): ask bots to wait between requests (0 = no delay). UI guidance: use 5 to 10 seconds on high-traffic sites to reduce server load.
- Consolidate User-agents (toggle):
  Groups all rules by `User-agent` instead of by module.
  Improves robustness and readability for large bot lists.
- Custom Rules (textarea):
  Manual robots.txt directives appended after all generated rules. Since 3.2.1, each rule needs a `User-agent` line above it: the step names the lines that have none and the group they would join, one click writes `User-agent: *` above them, and saving, importing (Pro) and the "Allow AI search now" answer of the AI search notice are refused until every rule has one. The step also names the crawlers that have their own group: a crawler named in a group reads only the groups that name it.

Output impact:
- Adds `Crawl-delay` when set, at the end of the general group (since 3.2.1; before, it came after the last group and applied to whichever group that was).
- Controls the grouping format of the generated output.
- Appends user-provided directives at the end.
