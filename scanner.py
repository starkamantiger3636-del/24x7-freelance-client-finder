import urllib.request, urllib.parse, json, os, xml.etree.ElementTree as ET

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = "9037733165"
KEYWORDS = ["html", "css", "website", "web", "excel", "sheet", "data", "landing", "frontend", "script", "shopify", "wordpress", "react", "design", "app", "form", "page", "3d", "portfolio", "animation", "dashboard", "calculator", "menu", "booking", "ecommerce", "store", "resume", "cv", "video", "reels", "ad", "poster", "banner", "flyer", "logo", "presentation", "catalog"]
SEEN_FILE = "seen.txt"
seen = set(open(SEEN_FILE).read().splitlines()) if os.path.exists(SEEN_FILE) else set()
ua = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

def tg_send(text):
    payload = {"chat_id": CHAT_ID, "text": text}
    req = urllib.request.Request(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    try: urllib.request.urlopen(req, timeout=15)
    except Exception as e: print("TG Err:", e)

sent_count = 0

# 1. Freelancer.com Live Official Job Feed (Never Blocks Cloud IPs!)
try:
    root = ET.fromstring(urllib.request.urlopen(urllib.request.Request("https://www.freelancer.com/rss.xml", headers=ua), timeout=15).read())
    for item in root.findall("./channel/item")[:40]:
        pid = item.find("guid").text.strip()
        title = item.find("title").text.strip()
        link = item.find("link").text.strip()
        if pid not in seen and any(k in title.lower() for k in KEYWORDS):
            tg_send(f"💼 NEW FREELANCER JOB:\n{title}\n👉 {link}")
            seen.add(pid)
            sent_count += 1
            if sent_count >= 5: break
except Exception as e: print("FL Err:", e)

# 2. Google Web Index (Reddit + India Local + Social Hiring Posts)
queries = [
    "site:https://reddit.com OR site:https://reddit.com OR site:https://reddit.com hiring",
    "\"need a website\" OR \"looking for web developer\" OR \"website chahiye\" India",
    "\"need excel\" OR \"poster designer\" OR \"video editor needed\" freelance"
]

for q in queries:
    try:
        url = "https://news.google.com/rss/search?q=" + urllib.parse.quote(q) + "&hl=en-IN&gl=IN&ceid=IN:en"
        root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=15).read())
        for item in root.findall("./channel/item")[:6]:
            pid = item.find("guid").text.strip()
            title = item.find("title").text.strip()
            link = item.find("link").text.strip()
            if pid not in seen:
                tg_send(f"🌐 WEB/REDDIT CLIENT LEAD:\n{title}\n👉 {link}")
                seen.add(pid)
                sent_count += 1
    except Exception as e: print("Web Err:", e)

open(SEEN_FILE, "w").write("\n".join(list(seen)[-600:]))
print(f"Done. Sent {sent_count} leads.")
