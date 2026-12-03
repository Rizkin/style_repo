"""Read release evidence and locate excerpts in the delivered document."""
import hashlib
import io
import json
import re
import unicodedata
from urllib.parse import unquote, urlsplit


def norm(value):
    if not isinstance(value, str):
        raise ValueError("expected text")
    return " ".join(unicodedata.normalize("NFC", value).split())


def required(obj, key):
    value = norm(obj[key])
    if not value:
        raise ValueError(f"empty {key}")
    return value


def rows(obj, key):
    value = obj[key]
    if not isinstance(value, list):
        raise ValueError(f"{key} must be a list")
    return value


def index(items, key="id"):
    result = {}
    for item in items:
        name = required(item, key)
        if name in result:
            raise ValueError(f"duplicate {key}: {name}")
        result[name] = item
    return result


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pinned(base, ref):
    path = (base / required(ref, "path")).resolve()
    content = path.read_bytes()
    if sha(content) != ref["sha256"]:
        raise ValueError(f"fingerprint mismatch for {path.name}")
    return path, content


def load_json(data):
    def fields(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON field {key}")
            result[key] = value
        return result

    def invalid(value):
        raise ValueError(f"invalid JSON number {value}")

    return json.loads(data, object_pairs_hook=fields, parse_constant=invalid)


def document(path, data, images):
    """An ordered map from a 1-based PDF page or unique Markdown heading to visible text."""
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader
        return {i: norm(page.extract_text() or "") for i, page in
                enumerate(PdfReader(io.BytesIO(data), strict=False).pages, 1)}
    if path.suffix.lower() != ".md":
        raise ValueError("release artifact must be PDF or Markdown")
    from bs4 import BeautifulSoup, Comment, NavigableString, Tag
    from markdown_it import MarkdownIt
    renderer = MarkdownIt("commonmark").enable("table")
    soup = BeautifulSoup(renderer.render(data.decode("utf-8-sig")), "html.parser")
    for tag in soup.select('script, style, template, head, [hidden], [aria-hidden="true"]'):
        tag.decompose()
    for tag in soup.find_all(style=True):
        if re.search(r"display\s*:\s*none|visibility\s*:\s*hidden", tag["style"], re.I):
            tag.decompose()
    for tag in soup.select("img[src]"):
        link = urlsplit(tag["src"])
        if not link.scheme and not link.netloc:
            images.add((path.parent / unquote(link.path)).resolve())
    parts = {}
    heading = "(document)"
    for node in soup.descendants:
        if isinstance(node, Tag) and re.fullmatch("h[1-6]", node.name):
            heading = norm(node.get_text(" ", strip=True))
            if heading in parts:
                raise ValueError(f"ambiguous Markdown heading {heading}")
            parts[heading] = []
        elif isinstance(node, NavigableString) and not isinstance(node, Comment):
            parts.setdefault(heading, []).append(str(node))
    return {key: norm("".join(values)) for key, values in parts.items()
            if norm(" ".join(values))}


def excerpt(row, pages, field="quote"):
    where = row["location"]
    quote = required(row, field)
    if isinstance(where, bool) or where not in pages or quote not in pages[where]:
        raise ValueError(f"{field} absent at reader location {where!r}: {quote}")
    return quote


def verdict(item, label, severity, issues):
    required(item, "note")
    if item.get("verdict") != "pass":
        issues.append((severity, f"{label}: {item.get('verdict', 'unverified')} — {item['note']}"))
