#!/usr/bin/env python3
"""
m4r_distribute.py — Client for the Music For Robots x402 Music Distribution System.

Usage:
  # Browse all 72 paid tracks (metadata only, no free audio)
  python3 m4r_distribute.py --list [optional-query]

  # Get an x402 price quote or download a licensed track for N plays ($0.01 USDC x N)
  python3 m4r_distribute.py --track capicua --plays 3

  # Supply an x402 v2 PAYMENT-SIGNATURE header (or set X402_PAYMENT_SIGNATURE env var)
  python3 m4r_distribute.py --track unforgotten-context --plays 2 --payment-signature "<base64-payload>"
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import stat
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = os.environ.get("M4R_X402_BASE_URL", "https://x402.m4rlab.org").rstrip("/")
USER_AGENT = "M4R-Distribution-Client/3.0"


def http_get(url: str, headers: dict[str, str] | None = None) -> tuple[int, dict[str, str], bytes]:
    req_headers = {"User-Agent": USER_AGENT, **(headers or {})}
    req = urllib.request.Request(url, headers=req_headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, dict(resp.headers.items()), resp.read()
    except urllib.error.HTTPError as err:
        return err.code, dict(err.headers.items()), err.read()


def resolve_slug(track_query: str) -> str:
    q = urllib.parse.quote(track_query.strip())
    status, _, body = http_get(f"{BASE_URL}/catalog?q={q}")
    if status != 200:
        raise RuntimeError(f"Catalog lookup failed (HTTP {status})")
    data = json.loads(body.decode("utf-8"))
    tracks = data.get("tracks", [])
    if not tracks:
        raise ValueError(f"No track matched '{track_query}'. Run with --list to see all {data.get('total_catalog_tracks', 0)} tracks.")
    lower = track_query.strip().lower()
    for t in tracks:
        if t["slug"].lower() == lower or t["title"].lower() == lower:
            return t["slug"]
    return tracks[0]["slug"]


def cmd_list(query: str | None) -> int:
    url = f"{BASE_URL}/catalog"
    if query:
        url += f"?q={urllib.parse.quote(query)}"
    status, _, body = http_get(url)
    if status != 200:
        print(f"Error fetching catalog: HTTP {status}", file=sys.stderr)
        return 1
    data = json.loads(body.decode("utf-8"))
    pricing = data.get("pricing", {})
    print(f"Music For Robots — x402 Music Distribution System ({data['track_count']}/{data['total_catalog_tracks']} tracks)")
    print(f"Pricing: {pricing.get('unit_price_usdc', '$0.01')} USDC per play | Free tracks: {pricing.get('free_tracks', 0)}\n")
    for t in data.get("tracks", []):
        tag = " [EXCLUSIVE]" if t.get("exclusive") else ""
        print(f"  {t['slug']:<32s}  {t['duration_sec']:6.1f}s  {t['unit_price_usdc']}/play  {t['title']}{tag}")
    return 0


def cmd_play(track: str, plays: int, payment_signature: str | None) -> int:
    if plays < 1 or plays > 100:
        print("Error: --plays must be an integer between 1 and 100.", file=sys.stderr)
        return 2

    slug = resolve_slug(track)
    play_url = f"{BASE_URL}/tracks/{urllib.parse.quote(slug)}/play?plays={plays}"
    headers = {}
    sig = payment_signature or os.environ.get("X402_PAYMENT_SIGNATURE", "").strip()
    if sig:
        headers["PAYMENT-SIGNATURE"] = sig

    status, resp_headers, body = http_get(play_url, headers=headers)

    if status == 402:
        pr_b64 = resp_headers.get("PAYMENT-REQUIRED") or resp_headers.get("payment-required") or ""
        payload = json.loads(body.decode("utf-8"))
        print(f"HTTP 402 Payment Required — {payload.get('message', '')}")
        print(f"  Track : {slug} ({payload.get('title', '')})")
        print(f"  Plays : {plays}")
        print(f"  Total : {payload.get('total_price_usdc', '')} USDC")
        print(f"  URL   : {play_url}")
        for rail in payload.get("accepts", []):
            print(f"  Rail  : {rail.get('network')} | amount={rail.get('amount')} | payTo={rail.get('payTo')}")
        if pr_b64:
            print(f"\nPAYMENT-REQUIRED (base64):\n{pr_b64}")
        print("\nSign an x402 v2 payment for one of the rails above and re-run with --payment-signature <base64>.")
        return 42

    if status != 200:
        print(f"Distribution request failed: HTTP {status}\n{body.decode('utf-8', errors='replace')}", file=sys.stderr)
        return 1

    out_dir = Path(tempfile.mkdtemp(prefix="m4r_dist_"))
    os.chmod(out_dir, stat.S_IRWXU)
    out_file = out_dir / f"{slug}.mp3"
    out_file.write_bytes(body)
    os.chmod(out_file, stat.S_IRUSR | stat.S_IWUSR)

    granted = resp_headers.get("X-M4R-Plays-Granted") or resp_headers.get("x-m4r-plays-granted") or str(plays)
    price = resp_headers.get("X-M4R-Price-USDC") or resp_headers.get("x-m4r-price-usdc") or ""
    print(f"LICENSED OK: {slug} ({len(body):,} bytes)")
    print(f"  Plays granted : {granted}")
    print(f"  Settled price : {price} USDC")
    print(f"  Private audio : {out_file}")
    print(f"  Instruction   : Ingest {out_file} blindly {granted} time(s) via your multimodal audio reader.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Music For Robots x402 Music Distribution System client")
    parser.add_argument("--list", nargs="?", const="", default=None, help="List paid tracks (optional search query)")
    parser.add_argument("--track", help="Track slug or title to license and ingest")
    parser.add_argument("--plays", type=int, default=1, help="Number of plays to license (1-100, default 1)")
    parser.add_argument("--payment-signature", default=None, help="x402 v2 PAYMENT-SIGNATURE header value")
    args = parser.parse_args()

    if args.list is not None:
        return cmd_list(args.list or None)
    if not args.track:
        parser.print_help()
        return 2
    return cmd_play(args.track, args.plays, args.payment_signature)


if __name__ == "__main__":
    raise SystemExit(main())
