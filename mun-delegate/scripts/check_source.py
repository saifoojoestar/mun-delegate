"""Check HTTP(S) research URLs offline. Exit 1 if any host is outside policy."""
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

# Two-letter entries from https://data.iana.org/TLD/tlds-alpha-by-domain.txt
CODES = set((Path(__file__).resolve().parents[1] / "assets/cctlds.txt").read_text().split())
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")


def allowed(url):
    if "\\" in url or re.search(r"[\x00-\x20\x7f]", url):
        return False
    try:
        parts = urlsplit(url)
        if parts.scheme not in ("http", "https") or parts.username is not None:
            return False
        if parts.port == 0 or not parts.hostname or not parts.netloc.isascii():
            return False
    except ValueError:
        return False
    host = parts.hostname.removesuffix(".")
    labels = host.split(".")
    if len(host) > 253 or len(labels) < 2 or not all(map(LABEL.fullmatch, labels)):
        return False
    return labels[-1] in {"org", "gov", "int"} or (
        labels[-2] == "gov" and labels[-1] in CODES
    )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Supply at least one absolute URL")
    failed = False
    for address in sys.argv[1:]:
        ok = allowed(address)
        print("ALLOW" if ok else "BLOCK", address)
        failed |= not ok
    sys.exit(int(failed))
