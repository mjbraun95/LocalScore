# Local Score as a public app: draft plan (2026-12-13)

Matt said: "I want to make a public app!" This is a draft. Nothing has been built, deployed or signed up for yet.

## What changes when it goes public
Right now each person pastes their own Google key into the page. A public app can't work like that, because normal users won't make a key. So:
- **A small server is needed** that holds Matt's key and calls Google for the user. The key must never ship in the page.
- **Matt's Google bill grows with use.** Place Details with reviews has 1,000 free lookups a month, and each place check uses 2. That covers about 500 checks a month. After that it costs about $25 per 1,000 lookups (about $0.05 per check). An area ranking of 10 places costs about 20 lookups.
- **It needs a cap:** a daily limit per user and a global limit, plus a Google Cloud budget alert, so a bot or a viral day can't run up a bill.

## Recommended shape (my pick, cheap to change)
1. **Website first, installable on phones (PWA).** It's the same page as now, so there's no app-store review and no fees. App-store versions can come later if people use it.
2. **Host on Cloudflare Pages + one Worker as the key proxy.** The free tier covers this size, it has built-in rate limiting, and the page stays one file. (Vercel or Netlify would also work.)
3. **Free, with caps,** to start. Charging or ads can wait until there's real usage.

## Google terms check (must happen before launch; not yet verified)
I couldn't search the web this run (WebSearch was refused), so these are the points to check against the Google Maps Platform Terms and Service Specific Terms, not settled answers:
- **Caching:** only place IDs may normally be stored long-term. The current "Checked before" list saves names, ratings and averages in the browser. For a public app, save place IDs only and refetch.
- **Attribution:** show Google Maps attribution, and for each review show the author's name with a link to their profile, as Google requires.
- **Derived scores:** confirm that showing our own "locals' average" built from Google reviews is allowed. This is the biggest open risk.
- **Privacy:** a public site needs a short privacy note (what's logged, rate-limit IPs).

## What's needed from Matt
See "Questions for Matt" in status.md. The sign-ups (Cloudflare, Google Cloud billing for the production key) are Matt's to do.

## What I can build once the questions are answered (about 3-4h, all local, no deploy)
- A Worker proxy (search + details) with rate limits, run locally to test.
- Changes to index.html: no key box, calls go to the proxy, the saved list stores IDs only, attribution added.
- A test script that runs the page against mocked Google responses, and a checklist for Matt's first real test.
