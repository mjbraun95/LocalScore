# Local Score: app store, Google costs, ads (2026-12-14)

Answers to Matt's questions: what Google calls cost, whether ads can pay for them, and how hard store approval is.
Source: what I knew going in. WebSearch was refused again this run, so **prices and store rules are unverified**. Check them before spending money.

## 1. What Google calls cost
The current app makes 2 "Place Details with reviews" calls per restaurant (one Japanese, one English), and 1 search call per search.

| Call | Free each month | After that (approx.) |
|---|---|---|
| Place Details with reviews | 1,000 calls | about $25 per 1,000 ($0.025 each) |
| Text Search (with ratings) | 1,000 calls | about $35 per 1,000 ($0.035 each) |

- One restaurant check costs about **$0.05**. One area ranking of 10 places costs about **$0.54**.
- The free amount is shared by all users: about **500 restaurant checks a month in total.**

Monthly bill, if each user does 20 checks and 5 searches a month:

| Users | Checks | Approx. Google bill |
|---|---|---|
| 25 | 500 | $0 (inside free tier) |
| 100 | 2,000 | ~$75 |
| 1,000 | 20,000 | ~$1,100 |
| 10,000 | 200,000 | ~$11,700 |

**Ways to cut it (easy, I can do them):**
- Make only one details call per place instead of two. That halves the cost but gives fewer reviews. I'll test how much accuracy drops.
- Drop ratings from the search call (cheaper tier).
- Limit free users to N checks a day.

## 2. Can ads pay for it? Mostly no
- A banner ad earns roughly $0.001–0.003 per view. A full-screen ad earns roughly $0.01–0.02.
- A check costs about $0.05, so one ad per check covers only 2–40% of the cost.
- **"Pay to remove ads" alone loses money. What works is a limited free tier plus paid premium.** For example: free = 3 checks a day with ads; premium about ¥300–500 a month (~$2–3.50) for more checks, area ranking and no ads.
- Apple and Google take 15% of in-app purchases (small-business rate). Premium must be sold through their in-app purchase system.
- Break-even example: a premium user doing 60 checks a month costs ~$3 in Google calls. ¥500/month nets ~$2.80 after the store cut, so the cap has to be set carefully.

## 3. "Doesn't cost money": the fees you can't avoid
| Item | Cost |
|---|---|
| Apple Developer Program (needed for the App Store) | **$99/year** |
| Google Play developer account | **$25 once** |
| Cloudflare hosting (key proxy) | $0 at this size |
| Google calls | $0 up to ~500 checks/month total, then table above |
| Mac for building the iOS app | not needed: Expo's cloud build has a free tier |

## 4. How hard is store approval?
**Google Play: medium. Mostly waiting.**
- New personal accounts must first run a **closed test with 12 testers for 14 days** before going public. Matt would need 12 people (friends) to install it.
- It also needs identity verification, a privacy policy URL and a data-safety form.
- Review usually takes a few days.

**Apple App Store: medium-hard the first time. Usually 1–3 rejections, each fixed within days.**
- Apple rejects apps that are "just a website in a wrapper" (rule 4.2, minimum functionality). We should build it as a real app (React Native/Expo) with app-like features: location ("izakayas near me"), saved list, share sheet. Reusing the web page unchanged would likely be rejected.
- Required: a privacy policy, the App Privacy form, the tracking permission prompt if ads use tracking, in-app purchase for premium, and a "restore purchases" button.
- Showing Google's reviews needs Google's attribution. Apple can ask whether we have the right to show them.
- Review usually takes 1–2 days per try.

**Realistic timeline:**
| Phase | Time |
|---|---|
| Build the real app, proxy, premium/ads, privacy page | ~1–2 weeks of my work plus Matt testing |
| Android | +14 days closed test, then a few days of review |
| iOS | ~1–2 weeks including likely rejections |
| **Total to both stores** | **about 4–6 weeks** |

## 5. Suggested order (cheapest risk first)
1. Matt tests the current page with his own key. Does the locals' score match his gut? If not, no app is worth building.
2. Free public website (Cloudflare, $0) with daily caps. Watch real usage and cost for a few weeks.
3. If people use it: Android first ($25, the 12-tester test), then iOS ($99/yr).
