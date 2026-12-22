# Local Score: test v1 with your own Google key (about 10 minutes)

## A. Make the key (Google Cloud, one time)
1. Go to console.cloud.google.com and sign in with your Google account.
2. Top bar: project picker → **New project** → name it `local-score` → Create. Make sure it's selected.
3. Turn on billing: Menu → **Billing** → link a billing account (needs a card). Google requires this even for the free tier. The test stays inside the free amount (1,000 review lookups/month; each restaurant uses 2).
4. Turn on the API: Menu → **APIs & Services → Library** → search **"Places API (New)"** → Enable. Use the one with "(New)", not the old "Places API".
5. Make the key: **APIs & Services → Credentials → Create credentials → API key**. Copy it.
6. Lock the key: click the new key → **API restrictions → Restrict key** → tick only **Places API (New)** → Save. Leave "Application restrictions" on **None** for now, because a "Websites" restriction blocks the page when it's opened from your disk.
7. Safety cap (recommended): **APIs & Services → Places API (New) → Quotas** → set the per-day request limit to about **100**. Then a bug or a leaked key can't run up a bill.

## B. Run the test
1. Open `C:\Projects\LocalScore\index.html` in Chrome (double-click it, or drag it into a Chrome window).
2. The "Google API key" box is open. Paste the key → **Save**. It's stored only in this browser.
3. Tap **Show sample** once to see what a result looks like (no Google call).
4. Type the name of an izakaya you know (add the area, e.g. "Urizun Naha") → **Check**. Pick it from the list if several show up.
5. Do 2-3 places you know. For each, note: does the **Locals** score match your gut better than the Google overall score?
6. Try an area: `izakaya in Naha` → **Rank by locals** (top 10 uses about 20 lookups).

## C. Tell me
- For each place: the name, Locals / Visitors / Google numbers, and whether it felt right.
- Any red error text ("Google said: ..."). Copy it exactly.
- If nothing happens at all, or you see "Failed to fetch": the browser may be blocking calls from a file on disk. Tell me and I'll set up a tiny local server instead.

How it decides: Japanese-language reviews = locals, every other language = visitors. Google gives at most 5 reviews per request, so it pulls the Japanese and English sets (about 10 reviews). Tabelog has no API and bans scraping, so it's a link-out.
