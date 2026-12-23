import json, re

with open("index.html", "r", encoding="utf-8") as f:
    src = f.read()

checks = {
    "no_local_windows_path": not re.search(r"[A-Za-z]:\\Users\\", src),
    "no_raw_newline_in_csv": "csv = "\uFEFF紀錄\n"" in src,
    "safe_run_present": "function safeRun(" in src,
    "chart_fallback_present": "chartFallback" in src,
    "provenance_note_present": "非交易所 K 線" in src,
}
with open(".gitignore", "r", encoding="utf-8") as f:
    gi = f.read()
for forbidden in ("apple_v18_cfg.json", "news_zh_cache.json", "crypto_daily_rank.json", "coin_icons/", "__pycache__/"):
    checks[f"gitignore_{forbidden}"] = forbidden in gi

print(json.dumps(checks, ensure_ascii=False, indent=2))
assert all(checks.values()), "Release check failed!"
