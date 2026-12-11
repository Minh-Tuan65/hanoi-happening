#!/usr/bin/env python3
"""Discover public Hanoi event articles from Google News RSS.
Only creates candidates; it does NOT claim articles are verified events.
Uses Python standard library only.
"""
import json
import os
import re
import time
import hashlib
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta
from pathlib import Path
from email.utils import parsedate_to_datetime

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "candidates.json"
QUERIES = [
    'sự kiện Hà Nội',
    'lịch sự kiện Hà Nội',
    'triển lãm Hà Nội',
    'hội chợ lễ hội Hà Nội',
    'concert âm nhạc Hà Nội',
    'workshop Hà Nội cuối tuần',
]
UA = "Mozilla/5.0 (compatible; HanoiHappeningBot/1.0; +https://github.com/)"

def clean_html(value):
    value = re.sub(r"<[^>]+>", " ", value or "")
    return re.sub(r"\s+", " ", value).strip()

def fetch(query):
    params = urllib.parse.urlencode({"q": query + " when:14d", "hl": "vi", "gl": "VN", "ceid": "VN:vi"})
    url = "https://news.google.com/rss/search?" + params
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as response:
        data = response.read()
    root = ET.fromstring(data)
    rows = []
    for item in root.findall(".//item"):
        title = clean_html(item.findtext("title"))
        link = (item.findtext("link") or "").strip()
        pub = (item.findtext("pubDate") or "").strip()
        source_node = item.find("source")
        publisher = clean_html(source_node.text if source_node is not None else "")
        description = clean_html(item.findtext("description"))
        if not title or not link:
            continue
        try:
            dt = parsedate_to_datetime(pub).astimezone(timezone.utc)
            if dt < datetime.now(timezone.utc) - timedelta(days=15):
                continue
            published = dt.isoformat()
        except Exception:
            published = None
        key = hashlib.sha256((title.lower() + "|" + link).encode("utf-8")).hexdigest()[:20]
        rows.append({
            "id": key,
            "title": title,
            "url": link,
            "source_url": link,
            "publisher": publisher or "Google News",
            "source_name": publisher or "Google News",
            "published_at": published,
            "description": description[:500],
            "category": "Khác",
            "status": "candidate",
            "discovered_at": datetime.now(timezone.utc).isoformat(),
        })
    return rows

def main():
    found = {}
    failures = []
    for query in QUERIES:
        try:
            for item in fetch(query):
                found[item["id"]] = item
        except Exception as exc:
            failures.append(f"{query}: {type(exc).__name__}: {exc}")
        time.sleep(1)
    items = sorted(found.values(), key=lambda x: x.get("published_at") or "", reverse=True)[:150]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "query_count": len(QUERIES),
        "candidate_count": len(items),
        "candidates": items,
        "errors": failures,
        "note": "Bài viết tìm thấy từ Google News RSS. Cần mở nguồn và xác minh ngày/địa điểm trước khi coi là sự kiện."
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {len(items)} candidate articles to {OUT}")
    if failures:
        print("Some queries failed:")
        print("\n".join(failures))
    if not items:
        print("No candidates returned. This is not treated as a successful discovery of events.")

if __name__ == "__main__":
    main()
