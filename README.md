# Local Score

What do locals actually think of that izakaya? Local Score splits a Japanese restaurant's Google Maps reviews by language and compares how Japanese-language reviewers and everyone else rate it.

It is one HTML file with no build step, no dependencies and no server.

## What it does

- **Ideas page:** pick an area, then tap an idea such as yakitori, a standing bar or oden.
- **Ranking:** compare up to 20 places by Japanese-language average, adjusted score, visitors' average or Google's overall score.
- **Adjusted score:** a small-sample correction that mixes in two imaginary 3.5-star reviews, so one 5-star review can't top the list.
- **Place page:** both averages side by side, with the reviews behind them.
- **Saved places and a monthly usage count**, kept only in your browser.

## Try it

Open `index.html` in a browser and tap **See a sample result**. No key needed.

For live searches you need your own Google key:

1. Create a project in [Google Cloud](https://console.cloud.google.com/) and turn on billing.
2. Enable **Places API (New)** and create an API key.
3. Restrict the key to Places API (New), and set a low daily quota.
4. Paste it under **Google API key** in the app. It is stored only in your browser and sent only to Google.

Google charges for use beyond its free monthly allowance.

## Known limits

- Google returns at most 5 reviews per request. The app asks in Japanese and in English and merges the results, so a score rests on 10 reviews at most. Treat it as a hint.
- Review language is only a stand-in for "local". A visitor from Tokyo counts as local in Okinawa, and a resident writing in English does not.
- Reviews with stars but no text may have no language, and currently count as visitors.

Next step: testing whether the split still says something useful across all of a restaurant's reviews.

The other Markdown files are working notes from building this.

Places, ratings, reviews and photos come from Google Maps. This project is not affiliated with Google.
