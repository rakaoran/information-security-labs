"""Small, bounded crawler for the web security lab's designated practice site."""

import argparse
import time
from collections import deque
from html.parser import HTMLParser
from urllib.parse import urldefrag, urljoin, urlparse
from urllib.request import Request, urlopen

START = "https://books.toscrape.com/"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.extend(value for name, value in attrs if name == "href" and value)


def normalized(base: str, href: str, host: str) -> str | None:
    url = urldefrag(urljoin(base, href)).url
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or parsed.netloc != host:
        return None
    return url


def crawl(start: str = START, limit: int = 10, delay: float = 2.0) -> list[str]:
    if limit < 1 or delay < 2:
        raise ValueError("limit must be positive and delay at least two seconds")
    host = urlparse(start).netloc
    queue, seen, visited = deque([start]), {start}, []
    last_request = None
    while queue and len(visited) < limit:
        url = queue.popleft()
        if last_request is not None:
            time.sleep(max(0, delay - (time.monotonic() - last_request)))
        request = Request(url, headers={"User-Agent": "SecurityLab/1.0 (educational crawler)"})
        last_request = time.monotonic()
        try:
            with urlopen(request, timeout=10) as response:
                if "text/html" not in response.headers.get("Content-Type", ""):
                    continue
                html = response.read(1_000_000).decode("utf-8", errors="replace")
        except Exception as exc:
            print(f"Skipped {url}: {exc}")
            continue
        visited.append(url)
        links = Links()
        links.feed(html)
        for href in links.hrefs:
            next_url = normalized(url, href, host)
            if next_url and next_url not in seen:
                seen.add(next_url)
                queue.append(next_url)
    return visited


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    for page in crawl(limit=args.limit):
        print(page)
