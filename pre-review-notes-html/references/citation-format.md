# HTML citations

For a textbook preview, put machine-readable markers in the private companion below.
In the page, credit figures and tables by readable edition and title or figure number.
Keep required credits and requested visible references. Check captions in the browser.

For inline citations use compact literal markers in text: `[source:S001|PDF p. 18]` or
`[assessment:S004|2023 final Q2(b)]`. They may be inside a small span or a link but do not
split one marker across tags. With source indexes off, a plain citation span needs no
source-list section. If the index is enabled, a local source-list anchor can carry the full
title and locator. Remote reading links use verified HTTPS
URLs. Inline references in a folded answer become visible when opened.

The shared citation checker reads text nodes for HTML, excluding comments, scripts and
styles. It verifies source IDs and locator syntax, not semantic support or full coverage.
Use the HTML builder as well to check local anchors/assets; neither replaces source review.

For book previews or an explicit request for citation-free body text, supply `--evidence evidence.md` to the
builder and citation validator. This local companion has one `## <exact-anchor>` section per
mapped teaching section or question, with K IDs, the claim being supported and literal source
markers. For example, `## Q001` must carry citations supporting Q001's answer. Every uncited
folded answer requires its own mapped anchor. The builder checks anchors and source IDs,
then records the companion's hash. In preview mode, keep the original file with the private
chapter source for rechecks. The builder leaves it out of the reading folder. Knowledge and
exam builds still copy a supplied companion to the folder without linking it in the outline.
Verify claim support during the second pass. Retain necessary attribution.
