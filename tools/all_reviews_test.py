"""Do Japanese-language and other reviewers rate the same izakaya differently, across ALL its reviews?

  python tools/all_reviews_test.py --self-test   check the maths offline, no account needed
  python tools/all_reviews_test.py --fetch       download the reviews with Apify, then report
  python tools/all_reviews_test.py               report on the last download

Add --tourist to use the second set, izakayas in tourist areas. Each set has its own download file.
--fetch reads APIFY_TOKEN from .env.local. Downloads stay in data/. Git ignores both.
"""
import base64, json, math, re, struct, sys, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.apify.com/v2"
MAX_USD = 2          # Apify stops the run at this charge
MAX_PER_PLACE = 1500
MIN_SIDE = 10        # fewer reviews than this on either side is "too few"

# name, Google feature id, why it was picked. The guesses were written down before any reviews were fetched.
PLACES = [
    ("Edo Ichi (Otsuka)", "0x60188d742d2b35f7:0xa230e576c1125d4f", "old-school sake bar; guess: Japanese higher"),
    ("Iseto (Kagurazaka)", "0x60188c5a8a6211bf:0x9b586093934c7b63", "quiet, strict sake house; guess: visitors higher"),
    ("Shinsuke (Yushima)", "0x60188c210c9c803b:0x62de2e7630b0a3c0", "famous, in guidebooks; guess: visitors higher"),
    ("Goen (Ikebukuro)", "0x60188d0054db6ce3:0xb99f5552f018d2d3", "English menus, big station; guess: visitors higher"),
    ("Kagahiro (Edogawabashi)", "0x60188c545b883d95:0xb9ec94b5c98b7764", "neighbourhood place; guess: no real gap"),
]
TOURIST = [
    ("Shin Hinomoto (Yurakucho)", "0x60188befede5069f:0x89737e2b83d01e2d", "English-run, under the tracks; guess: visitors higher"),
    ("Ucchan (Omoide Yokocho)", "0x60188cd710c8eb9f:0x80541da95daa92ba", "grill bar in a tourist alley; guess: visitors higher"),
    ("Yasubee (Omoide Yokocho)", "0x60188cd711b5daab:0xfe6d6ef0c1ae94a5", "same alley, low Google score; guess: no real gap"),
    ("Shochan (Asakusa)", "0x60188ec0403b2baf:0x9784ecab85630d95", "Hoppy Street stew bar; guess: visitors higher"),
    ("TORA (Shibuya)", "0x60188d4e4db3e5ff:0x531b00d901558178", "nightlife area; guess: visitors higher"),
]
if "--tourist" in sys.argv:
    PLACES, DATA = TOURIST, ROOT / "data" / "tourist_reviews.json"
else:
    DATA = ROOT / "data" / "all_reviews.json"


def place_id(feature):
    a, b = (int(x, 16) for x in feature.split(":"))
    raw = b"\x0a\x12\x09" + struct.pack("<Q", a) + b"\x11" + struct.pack("<Q", b)
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def side(review):
    """'ja', 'other', or None when a review has no words to judge the language by."""
    text = (review.get("text") or "").strip()
    if not text:
        return None
    lang = (review.get("originalLanguage") or "").lower()
    if lang:
        return "ja" if lang.startswith("ja") else "other"
    return "ja" if re.search(r"[\u3040-\u30ff]", text) else None


def stats(stars):
    n = len(stars)
    if not n:
        return 0, None, None
    mean = sum(stars) / n
    var = sum((s - mean) ** 2 for s in stars) / (n - 1) if n > 1 else 0
    return n, mean, var


def compare(reviews):
    groups = {"ja": [], "other": [], None: []}
    for r in reviews:
        if r.get("stars"):
            groups[side(r)].append(r["stars"])
    (nj, mj, vj), (no, mo, vo), (nx, mx, _) = (stats(groups[k]) for k in ("ja", "other", None))
    out = dict(nj=nj, mj=mj, no=no, mo=mo, nx=nx, mx=mx, gap=None, margin=None, verdict="too few reviews")
    if nj >= MIN_SIDE and no >= MIN_SIDE:
        out["gap"] = mo - mj
        out["margin"] = 1.96 * math.sqrt(vj / nj + vo / no)
        real = abs(out["gap"]) > out["margin"]
        out["verdict"] = ("visitors higher" if out["gap"] > 0 else "Japanese higher") if real else "no clear gap"
    return out


def report(items):
    f = lambda v: " -  " if v is None else f"{v:.2f}"
    seen, by = set(), {}
    for r in items:
        rid = r.get("reviewId")
        if rid and rid in seen:
            continue
        seen.add(rid)
        by.setdefault(r.get("placeId"), []).append(r)
    print(f"{'place':<27}{'got/listed':>12}{'Japanese':>13}{'other':>13}{'no text':>13}{'gap':>15}  verdict")
    for name, feature, why in PLACES:
        rs = by.get(place_id(feature), [])
        c = compare(rs)
        listed = next((r["reviewsCount"] for r in rs if r.get("reviewsCount")), "?")
        gap = "-" if c["gap"] is None else f"{c['gap']:+.2f} +/-{c['margin']:.2f}"
        cell = lambda m, n: f"{f(m)} ({n})"
        print(f"{name:<27}{str(len(rs)) + '/' + str(listed):>12}{cell(c['mj'], c['nj']):>13}{cell(c['mo'], c['no']):>13}"
              f"{cell(c['mx'], c['nx']):>13}{gap:>15}  {c['verdict']}")
        print(f"{'':<27}{why}")
    print("\ngap = other minus Japanese. +/- is the 95% margin; a gap smaller than that could be chance.")


def call(path, token, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Apify said {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")


def fetch():
    env = ROOT / ".env.local"
    m = re.search(r"^APIFY_TOKEN=[ \t]*(\S+)", env.read_text("utf-8-sig") if env.exists() else "", re.M)
    if not m:
        sys.exit("Paste your Apify token after APIFY_TOKEN= in .env.local first.")
    token = m.group(1)
    run = call(f"/acts/compass~google-maps-reviews-scraper/runs?maxTotalChargeUsd={MAX_USD}", token, {
        "placeIds": [place_id(f) for _, f, _ in PLACES], "maxReviews": MAX_PER_PLACE,
        "reviewsSort": "newest", "reviewsOrigin": "google", "language": "en", "personalData": False})["data"]
    print("run started:", run["id"], flush=True)
    while run["status"] in ("READY", "RUNNING", "TIMING-OUT", "ABORTING"):
        time.sleep(10)
        run = call(f"/actor-runs/{run['id']}", token)["data"]
    print("run ended:", run["status"], "| cost USD:", run.get("usageTotalUsd"))
    items = call(f"/datasets/{run['defaultDatasetId']}/items?clean=true&format=json", token)
    DATA.parent.mkdir(exist_ok=True)
    DATA.write_text(json.dumps(items, ensure_ascii=False), "utf-8")
    if run["status"] != "SUCCEEDED":
        print("WARNING: the run did not finish, so these numbers are incomplete.")
    return items


def self_test():
    R = lambda s, lang, text="x": {"stars": s, "originalLanguage": lang, "text": text}
    assert place_id("0x60188d0054db6ce3:0xb99f5552f018d2d3") == "ChIJ42zbVACNGGAR09IY8FJVn7k"  # as Google Maps gives it for Goen
    assert compare([R(3, "ja"), R(4, "ja")] * 20 + [R(5, "en"), R(4, "ko")] * 20)["verdict"] == "visitors higher"
    assert compare([R(5, "ja"), R(4, "ja")] * 20 + [R(3, "en"), R(2, "en")] * 20)["verdict"] == "Japanese higher"
    assert compare([R(3, "ja"), R(5, "ja")] * 20 + [R(3, "en"), R(5, "en")] * 20)["verdict"] == "no clear gap"
    assert compare([R(1, "ja")] * 5 + [R(5, "en")] * 5)["verdict"] == "too few reviews"
    c = compare([R(1, None, ""), R(5, "en", None), R(4, None, "おいしい"), R(4, None, "good")])
    assert (c["nj"], c["no"], c["nx"]) == (1, 0, 3)  # star-only and unknown reviews join neither side
    print("self-test passed")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--self-test" in sys.argv:
        self_test()
    elif "--fetch" in sys.argv:
        report(fetch())
    elif DATA.exists():
        report(json.loads(DATA.read_text("utf-8")))
    else:
        sys.exit("Nothing downloaded yet. Run with --fetch.")
