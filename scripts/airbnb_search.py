#!/usr/bin/env python3
"""Search Airbnb listings in Rupiah, with guests and bedrooms. Stdlib only, no login.

Idea and output fields from Olafs-World/airbnb-search (MIT, https://github.com/Olafs-World/airbnb-search).
Its ExploreSearch API stopped working (Nov 2026: every call returns InvalidRequestException), so this
reads the search page airbnb.com serves to browsers: the JSON in <script id="data-deferred-state-0">.
If Airbnb changes the page, this breaks; fall back to opening the same URL in the browser.

  python3 scripts/airbnb_search.py "Ubud, Bali" -i 2027-01-05 -o 2027-01-08 --adults 4 --min-bedrooms 2
  python3 scripts/airbnb_search.py "Gion, Kyoto" -i 2027-03-10 -o 2027-03-14 --adults 6 --entire --pages 2 --json
"""
import argparse
import base64
import json
import re
import sys
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"


def search_url(query, checkin=None, checkout=None, adults=None, children=None, infants=None,
               min_bedrooms=None, min_price=None, max_price=None, entire=False, currency="IDR", cursor=None):
    slug = urllib.parse.quote("--".join(p.strip().replace(" ", "-") for p in query.split(",")))
    params = [(k, v) for k, v in (
        ("checkin", checkin), ("checkout", checkout), ("adults", adults), ("children", children),
        ("infants", infants), ("min_bedrooms", min_bedrooms), ("price_min", min_price),
        ("price_max", max_price), ("currency", currency), ("cursor", cursor)) if v]
    if entire:
        params.append(("room_types[]", "Entire home/apt"))
    return f"https://www.airbnb.com/s/{slug}/homes?{urllib.parse.urlencode(params)}"


def _find(obj, key):
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        obj = obj.values()
    if isinstance(obj, (list, type({}.values()))):
        for v in obj:
            r = _find(v, key)
            if r is not None:
                return r
    return None


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        html = resp.read().decode("utf-8")
    m = re.search(r'<script id="data-deferred-state-0"[^>]*>(.*?)</script>', html, re.S)
    if not m:
        raise RuntimeError("no search data on page (blocked, CAPTCHA, or Airbnb changed the page)")
    return json.loads(m.group(1))


def _num(s):
    digits = "".join(c for c in (s or "") if c.isdigit())
    return int(digits) if digits else None


def parse(data):
    out = []
    for r in _find(data, "searchResults") or []:
        if r.get("__typename") != "StaySearchResult":
            continue
        line = (r.get("structuredDisplayPrice") or {}).get("primaryLine") or {}
        price = line.get("discountedPrice") or line.get("price") or ""
        listing = r.get("demandStayListing") or {}
        try:  # id is base64("DemandStayListing:<numeric id>")
            lid = base64.b64decode(listing.get("id", "")).decode().split(":")[-1]
        except Exception:
            lid = None
        info = [x.get("body") for x in (r.get("structuredContent") or {}).get("primaryLine") or []]
        rating = r.get("avgRatingLocalized") or ""
        m = re.match(r"([\d.]+) \((\d+)\)", rating)
        coord = (listing.get("location") or {}).get("coordinate") or {}
        out.append({
            "title": r.get("title"),
            "name": ((r.get("nameLocalized") or {}).get("localizedStringWithTranslationPreference")
                     or r.get("subtitle")),
            "url": f"https://www.airbnb.com/rooms/{lid}" if lid else None,
            "info": [i for i in info if i],  # e.g. "2 bedrooms", "2 king beds", "2 baths"
            "rating": float(m.group(1)) if m else None,
            "reviews": int(m.group(2)) if m else 0,
            "is_new": rating == "New",
            "badges": [b.get("text") for b in r.get("badges") or []],  # Guest favorite, Superhost
            "price": price,
            "price_num": _num(price),
            "price_note": line.get("qualifier", ""),  # "for 3 nights" = total before taxes
            "original_price": line.get("originalPrice"),
            "perks": [p.get("text") for p in r.get("paymentMessages") or []],  # Free cancellation...
            "lat": coord.get("latitude"), "lng": coord.get("longitude"),
        })
    cursors = (_find(data, "paginationInfo") or {}).get("pageCursors") or []
    return out, cursors


def search(query, pages=1, **kw):
    listings, cursors, url = [], [], search_url(query, **kw)
    for page in range(pages):
        if page:
            if page >= len(cursors):
                break
            url = search_url(query, cursor=cursors[page], **kw)
        found, cur = parse(fetch(url))
        listings += found
        cursors = cursors or cur
    return {"search_url": search_url(query, **kw), "listings": listings}


def main(argv=None):
    p = argparse.ArgumentParser(description="Search Airbnb listings (prices in Rupiah by default)")
    p.add_argument("query", help='location, e.g. "Ubud, Bali" or "Gion, Kyoto, Japan"')
    p.add_argument("-i", "--checkin")
    p.add_argument("-o", "--checkout")
    p.add_argument("--adults", type=int)
    p.add_argument("--children", type=int)
    p.add_argument("--infants", type=int)
    p.add_argument("--min-bedrooms", type=int)
    p.add_argument("--min-price", type=int, help="per night")
    p.add_argument("--max-price", type=int, help="per night")
    p.add_argument("--entire", action="store_true", help="whole place only")
    p.add_argument("--currency", default="IDR")
    p.add_argument("--pages", type=int, default=1, help="~18 listings per page")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        res = search(a.query, pages=a.pages, checkin=a.checkin, checkout=a.checkout, adults=a.adults,
                     children=a.children, infants=a.infants, min_bedrooms=a.min_bedrooms,
                     min_price=a.min_price, max_price=a.max_price, entire=a.entire, currency=a.currency)
    except Exception as e:  # network, blocked page, changed page structure
        sys.exit(f"Error: {e}")
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return
    print(f"🔎 {res['search_url']}\n{len(res['listings'])} listings")
    for l in sorted((l for l in res["listings"] if l["price_num"]), key=lambda l: l["price_num"]):
        rating = "baru" if l["is_new"] else f"⭐{l['rating']} ({l['reviews']})" if l["rating"] else "-"
        print(f"\n{l['name']} · {l['title']}\n  {' · '.join(l['info'])} · {rating} {' '.join(l['badges'])}\n"
              f"  💰 {l['price']} {l['price_note']} {'· ' + ', '.join(l['perks']) if l['perks'] else ''}\n"
              f"  🔗 {l['url']}")


if __name__ == "__main__":
    main()
