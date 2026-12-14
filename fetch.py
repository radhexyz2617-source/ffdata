"""Downloads the Forex Factory calendar and gold news into ff.json and news.json.
Runs on GitHub Actions. Uses only the Python standard library."""
import json, sys, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

UA = {"User-Agent": "Mozilla/5.0 (compatible; ffdata/1.0)"}
CAL_URLS = [
    "https://nfs.faireconomy.media/ff_calendar_thisweek.json",
    "https://cdn-nfs.faireconomy.media/ff_calendar_thisweek.json",
]
NEXT_URLS = [
    "https://nfs.faireconomy.media/ff_calendar_nextweek.json",
    "https://cdn-nfs.faireconomy.media/ff_calendar_nextweek.json",
]
NEWS_URL = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
    {"q": "gold price when:1d", "hl": "en-US", "gl": "US", "ceid": "US:en"})


def get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def first_json_list(urls):
    for u in urls:
        try:
            data = json.loads(get(u))
            if isinstance(data, list) and data:
                return data
            print("empty or not a list:", u)
        except Exception as e:
            print("failed:", u, e)
    return []


def write_if_changed(path, obj):
    new = json.dumps(obj, ensure_ascii=False, indent=1)
    try:
        if open(path, encoding="utf-8").read() == new:
            print(path, "unchanged")
            return
    except FileNotFoundError:
        pass
    open(path, "w", encoding="utf-8").write(new)
    print(path, "updated")


def calendar():
    this_week = first_json_list(CAL_URLS)
    if not this_week:
        print("calendar: no data, keeping the old ff.json")
        return
    events = this_week + first_json_list(NEXT_URLS)   # next week helps around the weekend
    seen, out = set(), []
    for e in events:
        key = (e.get("title"), e.get("country"), e.get("date"))
        if key not in seen:
            seen.add(key)
            out.append(e)
    write_if_changed("ff.json", out)


def news():
    try:
        root = ET.fromstring(get(NEWS_URL))
    except Exception as e:
        print("news: failed, keeping the old news.json", e)
        return
    items, seen = [], set()
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        src = (it.findtext("source") or "").strip()
        if src and title.endswith(" - " + src):
            title = title[: -(len(src) + 3)]
        try:
            t = int(parsedate_to_datetime(it.findtext("pubDate")).timestamp() * 1000)
        except Exception:
            continue
        if title and title.lower() not in seen:
            seen.add(title.lower())
            items.append({"title": title, "url": (it.findtext("link") or "").strip(), "src": src, "t": t})
    items.sort(key=lambda x: x["t"], reverse=True)
    if items:
        write_if_changed("news.json", items[:20])
    else:
        print("news: nothing found, keeping the old news.json")


if __name__ == "__main__":
    calendar()
    news()
    sys.exit(0)
