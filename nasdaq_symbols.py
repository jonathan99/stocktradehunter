#!/usr/bin/env python3
"""Download the NASDAQ symbols list and print it to the console."""

import urllib.request
import sys

NASDAQ_SYMBOLS_URL = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqlisted.txt"


def download_nasdaq_symbols(url: str) -> str:
    """Download the NASDAQ symbols list file from the given URL."""
    with urllib.request.urlopen(url) as response:
        return response.read().decode("utf-8")


def main() -> None:
    try:
        data = download_nasdaq_symbols(NASDAQ_SYMBOLS_URL)
    except urllib.error.URLError as e:
        print(f"Error downloading NASDAQ symbols: {e}", file=sys.stderr)
        sys.exit(1)

    print(data)


if __name__ == "__main__":
    main()
