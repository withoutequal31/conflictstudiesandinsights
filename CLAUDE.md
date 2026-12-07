# CSI Biweekly Conflict Insights — editing rules

Site: https://conflictstudiesandinsights.pages.dev (Cloudflare Pages, deploys `main`).
Each edition is a dated page (e.g. `15-28-sep-2026.html`); the current edition is also copied to `index.html`.
Weekly Brief pages (Apr–Sep 2026) are an archive and are not edited.

## Conflict statuses (map data in each edition's script, `CONFLICTS` list)
- Statuses (Priority / Active / Watch) are set by the CSI editor. Change one only when the editor says so.
- Russia–Europe tensions (`RUS-EUR`) is Watch, confirmed by the editor on 8 Oct 2026.

## Confidence ratings (Key Learning Topics)
Keep this scale and its wording; it appears in the "How to read the ratings" box:
- **Preliminary** — An early observation from this fortnight. It may change as more reporting comes in.
- **High confidence** — Several independent, reliable sources agree.
- **Medium confidence** — Credible reporting, but key facts come from one side or have not been independently verified.
- **Low confidence** — Thin or single-source reporting. Treat it as a possibility, not a finding.

For every learning topic in every edition:
1. Use the editor's rating from the topic's "Learning status" line.
2. Check it against the scale using the topic's own sources (who reported it, whether it was independently verified). If they disagree, flag it to the editor rather than changing the rating.
3. Write the one-line "why" beside the rating chip from those sources, e.g. "reported by one side, not independently verified".
4. If a topic has a split rating (e.g. medium on the event, lower on its effects), keep the chip short and explain the split in the "why" line.

## Questions in learning topics
The editor wants the questions in each learning topic ("Questions to ask", and the callout labelled "Question(s) to consider") phrased neutrally, not about "us": no "we", "our" or "us" (e.g. "Do counter-infiltration drills combine…", not "Do our counter-infiltration drills…"). Rephrase the editor's questions this way, and label the callout "Question to consider" / "Questions to consider" rather than "Question(s) for us". (Set 7 Dec 2026, from the 24 Nov – 8 Dec edition.)

## Each edition
- Check every source link opens. Reuters, ISW (understandingwar.org) and Caliber.az block automated checks, so list those for the editor to click.
- Add the previous edition to "Previous editions → Biweekly Conflict Insights" in the footer (newest first), above the Weekly Brief archive.
- Remove any draft banner and `noindex` tag before publishing.
- Keep the "Embedded in the CSI Monthly Insights app" CSS and script in every edition. csi-monthly-insights.pages.dev shows the latest brief inside its "Biweekly Brief" tab and sizes the frame from the `csi-brief-height` message.

## Conflicts Monitored timelines (every edition, from 11–24 Nov 2026)
The editor wants each theatre's "Latest development" to be the CSI dashboard's "Timeline so far" (csidashboard.pages.dev, data in `watchlist.json`), refreshed every time a new edition is published.
- Build each new edition from the previous one, so it keeps the timeline renderer (`c.timeline` in `renderDetail`, `.md-tl` styles).
- After filling in the editor's other content, run `python3 tools/sync-dashboard-timelines.py <edition>.html`, then copy the edition to `index.html`. It fetches the dashboard's current timelines, writes `timeline` for each tracked theatre, sets `latest` to a plain-text copy (the Monthly Insights app's text fallback reads `latest`) and removes the old write-up's `src`.
- Theatres not on the dashboard keep the editor's written `latest`; the script lists them. Tell the editor which ones. (Since 30 Nov 2026 the dashboard tracks all 15 brief conflicts.)
- Check the timeline source links like any other, and report entries dated after the edition's reporting period ends and any entries marked unverified.
- If the dashboard adds a theatre, add its id to `CODE` in the script.
