import json
import urllib.request
from datetime import datetime, timezone

OUT_FILE = "market_feed.json"
USD_TO_TWD = 32.42

def fetch_json(url, timeout=8):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))

def main():
    pools = {
        "watchlist": [
            {"symbol": "BTC-USD", "en": "BTC / Bitcoin", "label": "比特幣", "role": "加密市場龍頭", "price": 88450, "pct": 2.34, "cur": "美元"},
            {"symbol": "ETH-USD", "en": "ETH / Ethereum", "label": "以太幣", "role": "智慧合約核心資產", "price": 3120, "pct": -1.12, "cur": "美元"},
            {"symbol": "0050.TW", "en": "0050.TW / Yuanta Taiwan 50", "label": "元大台灣50", "role": "市值型 ETF", "price": 214.5, "pct": 0.82, "cur": "新台幣"},
            {"symbol": "2330.TW", "en": "2330.TW / TSMC", "label": "台積電", "role": "晶圓代工龍頭", "price": 1085, "pct": 1.40, "cur": "新台幣"},
            {"symbol": "NVDA", "en": "NVDA / NVIDIA", "label": "輝達", "role": "AI 晶片龍頭", "price": 138.2, "pct": 3.15, "cur": "美元"},
            {"symbol": "AAPL", "en": "AAPL / Apple", "label": "蘋果", "role": "消費電子生態系", "price": 248.6, "pct": -0.45, "cur": "美元"},
        ]
    }
    fear_greed = 9
    try:
        cg = fetch_json("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd&include_24hr_change=true")
        if "bitcoin" in cg:
            pools["watchlist"][0]["price"] = cg["bitcoin"]["usd"]
            pools["watchlist"][0]["pct"] = round(cg["bitcoin"].get("usd_24h_change", 0.0), 2)
        if "ethereum" in cg:
            pools["watchlist"][1]["price"] = cg["ethereum"]["usd"]
            pools["watchlist"][1]["pct"] = round(cg["ethereum"].get("usd_24h_change", 0.0), 2)
    except Exception as e:
        print("[WARN] CoinGecko fetch failed:", e)

    try:
        fng = fetch_json("https://api.alternative.me/fng/?limit=1")
        if fng.get("data"):
            fear_greed = int(fng["data"][0]["value"])
    except Exception as e:
        print("[WARN] FNG fetch failed:", e)

    payload = {
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "usd_to_twd": USD_TO_TWD,
        "fear_greed": fear_greed,
        "pools": pools,
    }
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"Wrote {OUT_FILE} successfully.")

if __name__ == "__main__":
    main()
