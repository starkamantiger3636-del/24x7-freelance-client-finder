import urllib.request, urllib.parse, json, os, xml.etree.ElementTree as ET

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = "9037733165"
KEYWORDS = ["html", "css", "website", "web", "excel", "sheet", "data", "landing", "frontend", "script", "shopify", "wordpress", "react", "design", "app", "form", "page", "3d", "portfolio", "animation", "threejs", "dashboard", "calculator", "menu", "booking", "ecommerce", "store", "resume", "cv", "video edit", "reels", "shorts", "ad", "ads", "poster", "banner", "flyer", "logo", "pitch deck", "presentation", "catalog", "social media"]
SEEN_FILE = "seen.txt"
seen = set(open(SEEN_FILE).read().splitlines()) if os.path.exists(SEEN_FILE) else set()
ua = {"User-Agent": "linux:cloud_client_finder:v6.0 (by /u/Alive-Bell1144)"}

def tg_send(text):
    payload = {"chat_id": CHAT_ID, "text": text}
    req = urllib.request.Request(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    try: urllib.request.urlopen(req, timeout=15)
    except Exception as e: print("TG Err:", e)

queries = [
    "site:https://reddit.com OR site:https://reddit.com OR site:https://reddit.com hiring (website OR poster OR ad OR logo OR excel OR video)",
    "\"need a website\" OR \"need a web designer\" OR \"looking for freelancer\" (Delhi OR Mumbai OR Bangalore OR Pune OR Noida OR Goa OR India)",
    "\"poster designer\" OR \"ad creative\" OR \"social media designer\" OR \"pitch deck\" hiring freelance India"
]

for q in queries:
    try:
        url = "https://news.google.com/rss/search?q=" + urllib.parse.quote(q) + "&hl=en-IN&gl=IN&ceid=IN:en"
        root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=15).read())
        for item in root.findall("./channel/item")[:5]:
            pid = item.find("guid").text.strip()
            title = item.find("title").text.strip()
            link = item.find("link").text.strip()
            if pid not in seen and any(w in title.lower() for w in ["[hiring]", "[task]", "hiring", "looking for", "need a website", "need web", "need excel", "chahiye"]):
                tg_send(f"🌐 24/7 CLOUD LEAD:\n{title}\n👉 {link}")
                seen.add(pid)
    except Exception as e: print("Web Err:", e)

for sub in ["slavelabour", "forhire", "DoneDirtCheap", "freelance_forhire"]:
    try:
        root = ET.fromstring(urllib.request.urlopen(urllib.request.Request(f"https://www.reddit.com/r/{sub}.rss?limit=20", headers=ua), timeout=15).read())
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("atom:entry", ns):
            pid = entry.find("atom:id", ns).text.strip()
            title = entry.find("atom:title", ns).text.strip()
            link = entry.find("atom:link", ns).attrib["href"]
            t_low = title.lower()
            if pid not in seen and ("[hiring]" in t_low or "[task]" in t_low or "urgent" in t_low or "need" in t_low) and any(k in t_low for k in KEYWORDS):
                tg_send(f"🚨 24/7 REDDIT CLIENT (r/{sub}):\n{title}\n👉 {link}")
                seen.add(pid)
    except Exception as e: print("RD Err:", e)

open(SEEN_FILE, "w").write("\n".join(list(seen)[-500:]))
