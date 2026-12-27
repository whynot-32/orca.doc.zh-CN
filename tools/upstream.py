"""Read the deployed manual. All network requests are to the two Orca documentation hosts."""
from __future__ import annotations

import hashlib
import json
import re
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlparse
from xml.etree import ElementTree

import requests
from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

SITE = "https://orca.dev"
MEDIA = "https://media.orca.dev"
ROUTE = re.compile(r"/docs(?:/[a-zA-Z0-9_-]+)*")
VIDEO = re.compile(r'/docs/videos/[\w.-]+\.(?:mp4|webm)')
_local = threading.local()


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode("utf-8"))


def dump(data) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def fetch(url: str, etag: str | None = None) -> tuple[bytes | None, str | None]:
    parts = urlparse(url)
    if parts.scheme != "https" or parts.netloc not in {"orca.dev", "media.orca.dev"} \
            or not parts.path.startswith("/docs") or ".." in parts.path:
        raise ValueError(f"Unsupported source URL {url}")
    if not hasattr(_local, "session"):
        session = requests.Session()
        retry = Retry(total=3, backoff_factor=0.8, status_forcelist=(429, 500, 502, 503, 504))
        session.mount("https://", HTTPAdapter(max_retries=retry))
        session.headers.update({"User-Agent": "OrcaZhDocsSync/1.0 (github.com/whynot-32/orca.doc.zh-CN)"})
        _local.session = session
    headers = {"If-None-Match": etag} if etag else {}
    response = _local.session.get(url, headers=headers, timeout=(12, 40), allow_redirects=False)
    if response.status_code == 304 and etag:
        return None, etag
    response.raise_for_status()
    if response.status_code != 200 or not response.content:
        raise ValueError(f"Incomplete response from {url}: {response.status_code}")
    return response.content, response.headers.get("ETag")


def inventory():
    sitemap, _ = fetch(SITE + "/docs/sitemap.xml")
    paths = {e.text.removeprefix(SITE) for e in ElementTree.fromstring(sitemap).findall(".//{*}loc")}
    if "/docs" not in paths or any(not ROUTE.fullmatch(p) for p in paths):
        raise ValueError("Unrecognized sitemap, refusing to change the catalog")
    home, _ = fetch(SITE + "/docs")
    ordered = list(dict.fromkeys(p for p in re.findall(r'href="([^"]+)"', home.decode()) if p in paths))
    listing, _ = fetch(SITE + "/docs/llms.txt")
    records = re.findall(r"(?m)^- \[.*?\]\(https://orca\.dev(/docs[^)]*)\): (.*?) \(\[raw markdown\]\((https://orca\.dev/[^)]+\.md)\)\)", listing.decode())
    by_path = {p: (description, url) for p, description, url in records}
    if paths != set(by_path):
        raise ValueError(f"Official listing and sitemap disagree: {sorted(paths ^ set(by_path))}. Try later.")
    return [(p, *by_path[p]) for p in ordered + sorted(paths - set(ordered))], sha(sitemap)


def metadata(raw: bytes):
    html = raw.decode()
    article = BeautifulSoup(html, "html.parser").article
    if not article or not article.h1:
        raise ValueError("Missing article on official site")
    anchors = [h["id"] for h in article.select("h2,h3,h4,h5,h6")]
    clips = {Path(v).stem: MEDIA + v for v in VIDEO.findall(html)}
    figures = []
    for img in article.select("img,video"):
        url = urljoin(SITE, img.get("poster") or img["src"])
        clip = clips.pop(Path(url).stem, None)
        figures.append({"poster": url, "video": clip})
    if clips:
        raise ValueError(f"Unmatched video: {clips}")
    return {"anchors": anchors, "media": figures}


def cache_key(path: str) -> str:
    if not ROUTE.fullmatch(path):
        raise ValueError(path)
    return path.strip("/").replace("/", ".") + ".json"


def read_page(record, cache: Path, revision: str, full: bool):
    path, description, url = record
    old = cache / cache_key(path)
    previous = json.loads(old.read_text("utf8")) if old.exists() else {}
    body, etag = fetch(url, None if full else previous.get("etag"))
    if body is None:
        text = previous["markdown"]
    else:
        text = body.decode("utf8").replace("\r\n", "\n").strip() + "\n"
    if not text.startswith("# ") or not text.startswith("Source: " + SITE + path + "\n", text.index("\n") + 2) \
            or (body is not None and not body.endswith(b"\n")):
        raise ValueError(f"Missing source attribution or truncated response: {url}")
    if full or previous.get("revision") != revision or previous.get("markdown") != text \
            or previous.get("description") != description:
        html, _ = fetch(SITE + path)
        extra = metadata(html)
    else:
        extra = {key: previous[key] for key in ("anchors", "media")}
    tokens = MarkdownIt().parse(text)
    if len(extra["anchors"]) + 1 != sum(t.type == "heading_open" for t in tokens) \
            or len(extra["media"]) != text.count("[Figure:"):
        raise ValueError(f"Markdown/HTML disagree: {path}")
    page = dict(path=path, description=description, markdown=text, **extra)
    write(old, dump(dict(page, etag=etag, revision=revision)))
    return page


def read_site(cache: Path, full: bool = False):
    records, revision = inventory()
    with ThreadPoolExecutor(max_workers=5) as pool:
        return list(pool.map(lambda rec: read_page(rec, cache, revision, full), records))


def asset_path(url: str) -> Path:
    name = urlparse(url).path.rsplit("/", 1)[-1]
    if not re.fullmatch(r"[\w-]+\.(?:mp4|webm|png|webp|jpg|jpeg|gif)", name):
        raise ValueError(f"Unsupported media path {url}")
    folder = "videos" if name.endswith((".mp4", ".webm")) else "images"
    return Path("assets", folder, name)


def read_media(pages, cache: Path, full: bool = False):
    urls = {url for page in pages for item in page["media"] for url in item.values() if url}
    if len({asset_path(url) for url in urls}) != len(urls):
        raise ValueError("Multiple media files with the same local name")
    info = cache / "media.json"
    previous = json.loads(info.read_text("utf8")) if info.exists() else {}

    def load(url):
        path = cache / asset_path(url)
        old = previous.get(url, {})
        etag = old.get("etag") if path.exists() and not full else None
        data, tag = fetch(url, etag)
        downloaded = data is not None
        if not downloaded:
            data = path.read_bytes()
            if sha(data) != old["sha256"]:
                raise ValueError(f"Stale cache, use check --full: {url}")
        valid = {".jpg": b"\xff\xd8", ".jpeg": b"\xff\xd8", ".webp": b"RIFF",
                 ".png": b"\x89PNG", ".gif": b"GIF8", ".webm": b"\x1a\x45\xdf\xa3"}
        if not (data[4:8] == b"ftyp" if path.suffix == ".mp4" else data.startswith(valid[path.suffix])):
            raise ValueError(f"Invalid binary for {url}")
        if len(data) > 95_000_000:
            raise ValueError(f"Large media file requires review: {url}")
        if downloaded:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        return url, {"etag": tag, "sha256": sha(data)}

    with ThreadPoolExecutor(max_workers=4) as pool:
        items = dict(pool.map(load, sorted(urls)))
    write(info, dump(items))
    return {key: value["sha256"] for key, value in items.items()}
