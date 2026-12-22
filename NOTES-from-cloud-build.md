Identity: local-score — app that splits Google Maps reviews of Japanese restaurants/izakayas into locals (Japanese-language) vs visitors, so Matt sees how good a place really is.
needs-matt: 2
autonomy-left: 0
waiting-on: Google Places API key + 5-minute test on his laptop
review-time: 10m
progress: 90%
state: waiting

Updated: 2026-12-08 20:30 JST (built in the cloud Jorbis chat, nothing ran on Matt's PC)
State: v1 built and tested against mocked Google responses (search, area ranking, detail view, saved list, usage counter, dark mode, phone layout). Not yet run against the real API (needs Matt's key).
Last run: n/a (no watcher run; no Claude Code chat on the PC yet)

How it works:
- One HTML file (local-score.html, this folder). Open it in a browser; no server, no install.
- Calls Google Places API (New) straight from the browser with Matt's own key (stored only in that browser).
- Per place: fetches details twice (languageCode ja + en), merges up to ~10 reviews, classifies by the review's original language: ja = local, anything else = visitor.
- Shows Google overall vs locals' avg vs visitors' avg, a verdict (hype / gem / agree), Google Maps link and a Tabelog search link.
- Area mode: type "izakaya in Naha" -> rank top 5/10/20 by locals' score (shrunk toward 3.5 for small samples).
- Saves checked places (last 50) and counts monthly API use vs the free tier.

Limits / decisions:
- Google gives max 5 reviews per request; no reviewer history via API. Language is only a proxy for local.
- Tabelog: no public API, scraping is against their terms, so it's a link-out only. An extension "Tabe Maps" already overlays Tabelog scores on Google Maps (small, ~300 users).
- Cost: Place Details with reviews = 1,000 free/month then $25 per 1,000; each place check uses 2. Text search 1,000 free/month.

Next step: Matt makes a Places API (New) key (restrict to Places API), opens the file, taps "Show sample", then checks 2-3 izakayas he knows.

Questions for Matt:
1. Good enough as a personal tool, or should it become a public app (hosted site/phone app; needs a server-side key and a ToS check)?
