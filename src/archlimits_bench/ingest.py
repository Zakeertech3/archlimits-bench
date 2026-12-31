from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv
from firecrawl import Firecrawl

SOURCES_PATH = Path("data/sources.json")
RAW_DIR = Path("data/raw")
FIRECRAWL_DELAY_SECONDS = 6.5


def _looks_like_html(text: str) -> bool:
    head = text.lstrip()[:100].lower()
    return head.startswith(("<!doctype html", "<html"))


def fetch_direct_markdown(url: str, mode: str) -> str | None:
    target_url = f"{url.rstrip('/')}.md" if mode == "dot_md" else url
    headers = {"Accept": "text/markdown, text/plain;q=0.9"}
    try:
        resp = httpx.get(
            target_url,
            headers=headers,
            follow_redirects=True,
            timeout=30.0,
        )
        resp.raise_for_status()
        text = resp.text.strip()
        if len(text) < 200 or _looks_like_html(text):
            return None
        return text
    except httpx.HTTPError:
        return None


def fetch_via_firecrawl(client: Firecrawl, url: str) -> str:
    doc = client.scrape(url, formats=["markdown"])
    markdown = getattr(doc, "markdown", None)
    if not markdown or len(markdown.strip()) < 100:
        raise RuntimeError(f"Firecrawl returned empty/short markdown for {url}")
    return markdown.strip()


def ingest_all(force: bool = False) -> None:
    load_dotenv()
    api_key = os.getenv("FIRECRAWL_API_KEY", "")
    if not api_key.startswith("fc-"):
        raise RuntimeError("Missing or invalid FIRECRAWL_API_KEY in .env")

    client = Firecrawl(api_key=api_key)
    sources: list[dict[str, Any]] = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    credits_used = 0
    firecrawl_calls = 0

    for item in sources:
        vendor = item["vendor"]
        service = item["service"]
        url = item["url"]
        method = item["fetch_method"]
        slug = f"{vendor}_{service}"
        md_path = RAW_DIR / f"{slug}.md"
        meta_path = RAW_DIR / f"{slug}.meta.json"

        if md_path.exists() and meta_path.exists() and not force:
            print(f"[SKIP] {slug} (already cached)")
            continue

        markdown: str | None = None
        actual_method = method

        if method == "llms_txt":
            markdown = fetch_direct_markdown(url, item.get("direct_mode", "accept_markdown"))
            if markdown is None:
                print(f"[FALLBACK] {slug} direct markdown unavailable -> using Firecrawl")
                actual_method = "firecrawl"

        if markdown is None:
            if firecrawl_calls > 0:
                time.sleep(FIRECRAWL_DELAY_SECONDS)
            markdown = fetch_via_firecrawl(client, url)
            firecrawl_calls += 1
            credits_used += 1

        sha256 = hashlib.sha256(markdown.encode("utf-8")).hexdigest()
        scraped_at = datetime.now(UTC).isoformat()

        md_path.write_text(markdown, encoding="utf-8")
        meta = {
            "vendor": vendor,
            "service": service,
            "url": url,
            "fetch_method": actual_method,
            "scraped_at": scraped_at,
            "sha256": sha256,
            "chars": len(markdown),
        }
        meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print(
            f"[OK]   {slug:<26} | {actual_method:<9} | "
            f"{len(markdown):>7,} chars | sha256:{sha256[:8]}"
        )

    print(f"\nDone. Estimated Firecrawl credits used this run: {credits_used}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest official cloud quota docs.")
    parser.add_argument("--force", action="store_true", help="Re-fetch cached docs.")
    args = parser.parse_args()
    ingest_all(force=args.force)


if __name__ == "__main__":
    main()
