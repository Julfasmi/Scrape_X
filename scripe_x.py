from playwright.sync_api import sync_playwright
import csv
import time
import json
import os
from datetime import datetime
import urllib.parse

# =============================
# KONFIGURASI
# =============================
KEYWORDS = [
    "motor mogok",
    "mobil mogok"
]

START_DATE = datetime(2025, 11, 25)
END_DATE   = datetime(2025, 12, 10)

MAX_TWEETS = 5000
SCROLL_LIMIT = 120

OUTPUT_FILE = "hasil_scrape.csv"
COOKIES_FILE = "cookies_x.json"

# =============================
# FILTER & UTIL
# =============================
def is_valid_text(text: str) -> bool:
    text_l = text.lower()

    blacklist = [
        "http", "https", "promo", "free", "bitcoin",
        "airdrop", "crypto", "grok", "ai generated"
    ]

    return not any(b in text_l for b in blacklist)

def parse_date(date_str):
    try:
        return datetime.strptime(date_str[:10], "%Y-%m-%d")
    except:
        return None

# =============================
# LOAD DEDUP DARI CSV
# =============================
collected_ids = set()

if os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            collected_ids.add(row[0])

print(f"🔁 Dedup loaded: {len(collected_ids)} tweet")

# =============================
# MAIN
# =============================
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()

    # Load cookies
    with open(COOKIES_FILE, "r", encoding="utf-8") as f:
        context.add_cookies(json.load(f))

    page = context.new_page()
    page.goto("https://x.com/home", timeout=60000)
    time.sleep(5)

    print("✅ Login via cookies berhasil")

    total_count = len(collected_ids)

    with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if f.tell() == 0:
            writer.writerow(["tweet_id", "username", "text", "created_at", "keyword"])

        for keyword in KEYWORDS:
            if total_count >= MAX_TWEETS:
                break

            keyword_count = 0  # 🔹 counter per keyword
            print(f"\n🔍 Keyword: {keyword}")

            q = urllib.parse.quote(
                f"{keyword} lang:id since:{START_DATE.date()} until:{END_DATE.date()}"
            )

            page.goto(
                f"https://x.com/search?q={q}&src=typed_query&f=live",
                timeout=60000
            )

            time.sleep(5)

            for _ in range(SCROLL_LIMIT):
                tweets = page.locator("article")

                for i in range(tweets.count()):
                    if total_count >= MAX_TWEETS:
                        break

                    try:
                        tweet = tweets.nth(i)

                        link = tweet.locator("a[href*='/status/']").first.get_attribute("href")
                        if not link or "/status/" not in link:
                            continue

                        tweet_id = link.split("/status/")[-1]
                        if tweet_id in collected_ids:
                            continue

                        text = tweet.inner_text()
                        if not is_valid_text(text):
                            continue

                        username = tweet.locator("a[href^='/']").first.inner_text()

                        date_attr = tweet.locator("time").get_attribute("datetime")
                        tweet_date = parse_date(date_attr)
                        if not tweet_date or not (START_DATE <= tweet_date <= END_DATE):
                            continue

                        writer.writerow([
                            tweet_id,
                            username,
                            text.replace("\n", " "),
                            tweet_date.date(),
                            keyword
                        ])

                        collected_ids.add(tweet_id)
                        total_count += 1
                        keyword_count += 1  # 🔹 hitung per keyword

                        if total_count % 100 == 0:
                            print(f"📦 Total: {total_count}")

                    except:
                        continue

                page.mouse.wheel(0, 5000)
                time.sleep(2)

            # ✅ PRINT HASIL PER KEYWORD
            print(f"✅ Keyword '{keyword}' berhasil mengambil {keyword_count} tweet")

    browser.close()

print(f"\n🎉 SELESAI — Total tweet terkumpul: {total_count}")
