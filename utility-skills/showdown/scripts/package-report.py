#!/usr/bin/env python3
"""Package a built Showdown report and its evidence as a folder to publish.

Usage: python3 package-report.py <showdown-dir> <new-folder> [--user NAME ...]

Reads <showdown-dir>/index.html, built by build-report.py, and writes a copy to
<new-folder> with every file the report links to and every file those pages load.
The showdown folder is only read. In the copies, .md becomes .txt, and local paths
and the username are replaced.

stdout: the file list as JSON, {"files": [{"as": ..., "path": ...}]}.
stderr: what was scrubbed, what needs a look, and the totals.
Exits 1 and writes nothing when a linked file is missing, the package is over the
Claude artifact limits, or a local path or username would remain.
"""

import argparse
import collections
import getpass
import glob
import html
import json
import os
import pathlib
import posixpath
import re
import sys
import urllib.parse
from html.parser import HTMLParser

MIB = 1024 * 1024
MAX_FILES, MAX_FILE, MAX_TOTAL = 256, 32 * MIB, 64 * MIB

PAGES = {".html", ".htm"}
SCRIPTS = {".js", ".mjs"}
DATA = {".json", ".webmanifest"}
FONTS = {".woff", ".woff2", ".ttf", ".otf"}
LOADING_RELS = {"stylesheet", "icon", "apple-touch-icon", "mask-icon", "manifest", "preload", "modulepreload", "prefetch"}

# Usernames that are also everyday words in code: replaced inside paths only.
GENERIC_USERS = {"user", "users", "admin", "root", "home", "main", "test", "guest", "node", "runner", "ubuntu", "dev", "app"}

EVIDENCE_BLOCK = re.compile(r'(<script type="application/json" id="evidence-text">)(.*?)(</script>)', re.S)
HREF = re.compile(r'(\bhref=")([^"]*)(")')
DATA_URI = re.compile(r"(data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+)")
CSS_URL = re.compile(r"url\(\s*(?:\"([^\"]*)\"|'([^']*)'|([^)\s\"']+))\s*\)", re.I)
CSS_IMPORT = re.compile(r"@import\s+[\"']([^\"']+)[\"']", re.I)
SCHEME = re.compile(r"[a-zA-Z][a-zA-Z0-9+.-]*:")

parser = argparse.ArgumentParser(usage="package-report.py <showdown-dir> <new-folder> [--user NAME ...]")
parser.add_argument("showdown", type=pathlib.Path)
parser.add_argument("out", type=pathlib.Path)
parser.add_argument("--user", action="append", default=[], help="another username to scrub; repeatable")
args = parser.parse_args()

ROOT = args.showdown.resolve()
OUT = args.out.resolve()

detected = {getpass.getuser(), pathlib.Path.home().name} - set(args.user)
USERS = sorted(set(args.user) | {u for u in detected if len(u) > 3 and u.lower() not in GENERIC_USERS}, key=len, reverse=True)
PATH_ONLY_USERS = sorted(detected - set(USERS))


def stop(title, lines=()):
    sys.exit("\n".join([f"error: {title}", *(f"  {line}" for line in lines), "Nothing was written."]))


def note(title, lines):
    if lines:
        print("\n".join([title, *(f"  {line}" for line in lines)]), file=sys.stderr)


# --- What a file refers to -------------------------------------------------------


class Page(HTMLParser):
    """Collect what a page loads, what it links to, and strings that may name a file."""

    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.loads, self.maybe, self.base, self._inside = [], [], "", None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = {name: value or "" for name, value in attrs}
        self._inside = tag if tag in ("script", "style") else None
        rels = set(attrs.get("rel", "").lower().split())
        for name, value in attrs.items():
            if tag == "base" and name == "href":
                self.base = value
            elif name in ("srcset", "imagesrcset"):
                self.loads += re.findall(r"(?:^|,\s+|\s,)\s*([^\s,]\S*?)(?=,?(?:\s|$))", value)
            elif name in ("src", "poster") or (tag == "object" and name == "data"):
                self.loads.append(value)
            elif tag == "link" and name == "href" and rels & LOADING_RELS:
                self.loads.append(value)
            elif tag in ("image", "use", "feimage") and name in ("href", "xlink:href"):
                self.loads.append(value)
            elif name == "style":
                self.loads += css_refs(value)
            else:
                self.maybe += [value, *re.split(r"[\s,]+", value)]

    def handle_endtag(self, tag):
        self._inside = None

    def handle_data(self, data):
        if self._inside == "style":
            self.loads += css_refs(data)
        elif self._inside == "script":
            self.maybe += script_refs(data)


def css_refs(text):
    return ["".join(groups) for groups in CSS_URL.findall(text)] + CSS_IMPORT.findall(text)


def script_refs(text):
    """Path-like pieces of a script. `${...}` and a string joined to a value become wildcards."""
    joined = [
        f"{prefix}*{suffix}"
        for _, prefix, _, suffix in re.findall(r"([\"'`])([^\"'`\s]*/[^\"'`\s]*)\1\s*\+(?:\s*[\w.$\[\]()]+\s*\+\s*([\"'`])([^\"'`\s]*)\3)?", text)
    ]
    folders = [prefix + "*" for _, prefix in re.findall(r"([\"'`])([^\"'`\s]*/)\1(?!\s*\+)", text)]
    for _ in range(3):
        text = re.sub(r"\$\{[^{}]*\}", "*", text)
    quoted = [value for _, value in re.findall(r"([\"'`])([^\"'`\n]+)\1", text)]
    return joined + folders + quoted + re.split(r"[\s\"'`<>(),;=|\\]+", text)


class Closure:
    """Every file the report needs, found by following references from page to page."""

    def __init__(self):
        self.files, self.seen = {}, set()
        self.broken, self.missing, self.hosts = [], set(), collections.defaultdict(set)

    def locate(self, base, ref):
        """The file `ref` names from folder `base`, inside the showdown folder, or None."""
        path = urllib.parse.unquote(re.split(r"[?#]", ref)[0])
        if not path or path.startswith("/") or "\0" in path:
            return None
        rel = posixpath.normpath(posixpath.join(base, path))
        try:
            full = ROOT / rel
            if full.is_dir() and (full / "index.html").is_file():
                rel, full = posixpath.join(rel, "index.html"), full / "index.html"
            inside = not rel.startswith("..") and ROOT in full.resolve().parents
            return posixpath.normpath(rel) if inside and full.is_file() else None
        except (OSError, ValueError):
            return None

    def start(self, report):
        for ref in HREF.findall(EVIDENCE_BLOCK.sub("", report)):
            target = html.unescape(ref[1])
            if target.startswith("#") or (SCHEME.match(target) and not target.startswith("file:")):
                continue
            found = self.locate("", target)
            if found:
                self.add(found, posixpath.dirname(found))
            else:
                self.broken.append(target)
        self.follow("index.html", report, "", ".html")

    def add(self, rel, page_dir):
        self.files[rel] = None
        full = ROOT / rel
        suffix = full.suffix.lower()

        if suffix in FONTS:
            for sibling in full.parent.iterdir():
                if re.match(r"(OFL|LICEN[CS]E)", sibling.name, re.I) and sibling.is_file():
                    self.files[posixpath.join(posixpath.dirname(rel), sibling.name)] = None

        if suffix in PAGES:
            page_dir = posixpath.dirname(rel)
        if suffix not in PAGES | SCRIPTS | DATA | {".css", ".svg"} or (rel, page_dir) in self.seen:
            return
        self.seen.add((rel, page_dir))
        if full.stat().st_size <= MAX_FILE:
            self.follow(rel, full.read_text(encoding="utf-8", errors="replace"), page_dir, suffix)

    def follow(self, rel, text, page_dir, suffix):
        own_dir = posixpath.dirname(rel)
        bases, loads, maybe = [own_dir], [], []
        if suffix in PAGES or suffix == ".svg":
            page = Page(text)
            loads, maybe = page.loads, page.maybe
            if page.base and not SCHEME.match(page.base):
                bases = [posixpath.join(own_dir, posixpath.dirname(page.base))]
        elif suffix == ".css":
            loads = css_refs(text)
        else:
            bases, maybe = [page_dir, own_dir], script_refs(text)

        for ref in dict.fromkeys(r.strip() for r in loads):
            if re.match(r"(https?:)?//", ref):
                self.hosts[urllib.parse.urlsplit(ref).hostname or ref].add(rel)
            elif ref and not ref.startswith("#") and (not SCHEME.match(ref) or ref.startswith("file:")):
                found = self.locate(bases[0], ref)
                if found:
                    self.add(found, page_dir)
                else:
                    self.missing.add(f"{rel} loads {ref}")

        for ref in dict.fromkeys(maybe):
            if not ref or len(ref) > 300 or SCHEME.match(ref) or not re.search(r"\w", ref):
                continue
            for base in dict.fromkeys(bases):
                matches = self.expand(base, page_dir, ref) if "*" in ref else [self.locate(base, ref)]
                for found in filter(None, matches):
                    if not any(part.startswith(".") for part in found.split("/")):
                        self.add(found, page_dir)

    def expand(self, base, page_dir, pattern):
        """Files matching a script's built-up path, kept to the page's own folder."""
        pattern = re.split(r"[?#]", pattern)[0]
        if pattern.startswith("/") or not re.search(r"\w", pattern) or "/" not in pattern:
            return []
        safe = "*".join(glob.escape(part) for part in re.split(r"\*+", pattern))
        found = []
        for full in glob.glob(str(ROOT / glob.escape(base) / safe)):
            rel = posixpath.normpath(pathlib.PurePath(os.path.relpath(full, ROOT)).as_posix())
            if not page_dir or rel.startswith(page_dir + "/"):
                found.append(self.locate("", urllib.parse.quote(rel)))
        return found


# --- Scrubbing ---------------------------------------------------------------------

FILE_URL = r"(?:file://)?"
NAME = r"[^\s/\\\"'`<>()\[\]|:]+"
EDGE = r"(?<![\w.~}])"
LEFT = r"(?:(?<![A-Za-z0-9])|(?<=\\[nrt]))"

RULES = [
    ("showdown folder", re.compile(FILE_URL + "(?:" + "|".join(re.escape(str(p)) for p in {ROOT, args.showdown.absolute()}) + r")(?:/|(?![\w.-]))"), "./"),
    ("agent scratch folder", re.compile(FILE_URL + rf"(?:/private)?/tmp/claude-\d+/{NAME}/{NAME}/(?:scratchpad/)?"), "tmp/"),
    ("temporary folder", re.compile(FILE_URL + EDGE + rf"(?:(?:/private)?/var/folders/{NAME}/{NAME}/\w/|(?:/private)?/tmp/)"), "tmp/"),
    ("home folder", re.compile(FILE_URL + EDGE + rf"/Users/{NAME}(?:/|(?![\w.-]))"), "~/"),
    ("home folder", re.compile(rf"file:///home/{NAME}/|{EDGE}/home/(?:{'|'.join(map(re.escape, detected | set(args.user)))})(?:/|(?![\w.-]))"), "~/"),
    ("home folder", re.compile(rf"(?:file:///)?\b[A-Za-z]:(?:\\{{1,2}}|/)Users(?:\\{{1,2}}|/){NAME}(?:\\{{1,2}}|/)"), "~/"),
    ("encoded project path", re.compile(rf"-Users-(?:{'|'.join(map(re.escape, detected | set(args.user)))})-[\w.-]*"), "-local-project"),
    ("drive", re.compile(FILE_URL + EDGE + rf"/Volumes/{NAME}/"), "drive/"),
]
if USERS:
    RULES.append(("username", re.compile(LEFT + "(?:" + "|".join(map(re.escape, USERS)) + ")(?![A-Za-z0-9])"), "user"))


def scrub(text, changes):
    """Replace local paths and usernames outside base64 data, counting each distinct change."""
    pieces = DATA_URI.split(text)
    for i in range(0, len(pieces), 2):
        for label, pattern, replacement in RULES:

            def swap(match):
                changes[(label, match.group(0), replacement)] += 1
                return replacement

            pieces[i] = pattern.sub(swap, pieces[i])
    return "".join(pieces)


def leftovers(text):
    text = DATA_URI.sub("", text)
    return [m.group(0) for _, pattern, _ in RULES for m in [pattern.search(text)] if m]


# --- Package -------------------------------------------------------------------------

report_path = ROOT / "index.html"
if not report_path.is_file():
    stop(f"{report_path} does not exist. Run build-report.py first.")
if OUT == ROOT or (OUT.exists() and (not OUT.is_dir() or any(OUT.iterdir()))):
    stop(f"{OUT} already has content. Name a new or empty folder.")

report = report_path.read_text(encoding="utf-8")
if not EVIDENCE_BLOCK.search(report):
    stop("this report has no evidence viewer. Rebuild it with build-report.py first.")

closure = Closure()
closure.start(report)
closure.files.pop("index.html", None)
if closure.broken:
    stop("the report links to files that are not in the showdown folder:", closure.broken)

sizes = {rel: (ROOT / rel).stat().st_size for rel in closure.files}
over = [f"{rel} is {size / MIB:.1f} MiB; the limit is {MAX_FILE // MIB} MiB a file" for rel, size in sizes.items() if size > MAX_FILE]
if len(sizes) + 1 > MAX_FILES:
    counts = collections.Counter(posixpath.dirname(rel) or "." for rel in sizes)
    over.append(f"{len(sizes) + 1} files; the limit is {MAX_FILES}. Fullest folders: " + ", ".join(f"{d} ({n})" for d, n in counts.most_common(4)))
if sum(sizes.values()) + len(report.encode()) > MAX_TOTAL:
    over.append(f"{(sum(sizes.values()) + len(report.encode())) / MIB:.1f} MiB in all; the limit is {MAX_TOTAL // MIB} MiB")
if over:
    stop("over the Claude artifact limits:", over)

RENAMED = {}
for rel in closure.files:
    if rel.lower().endswith(".md"):
        txt = rel[:-3] + ".txt"
        RENAMED[rel] = rel + ".txt" if (ROOT / txt).exists() else txt


def renamed_ref(base, ref):
    """`ref` pointing at the renamed copy, or unchanged."""
    found = closure.locate(base, html.unescape(ref))
    if found not in RENAMED:
        return ref
    ending = RENAMED[found][len(found) - 3:]
    return re.sub(r"\.md(?=[?#]|$)", lambda _: ending, ref, count=1, flags=re.I)


def rename_in_code(rel, text):
    base = posixpath.dirname(rel)
    return re.sub(r"[^\s\"'`<>(),;=|\\]+\.md(?:[?#][^\s\"'`<>(),;=|\\]*)?(?=[\s\"'`<>(),;|\\]|$)", lambda m: renamed_ref(base, m.group(0)), text, flags=re.I)


changed, dirty, package = {}, [], {}
for rel in closure.files:
    data = (ROOT / rel).read_bytes()
    name = RENAMED.get(rel, rel)
    changes = collections.Counter()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raw = data.decode("latin-1")
        if any(marker in raw for marker in [str(pathlib.Path.home()), *(u for u in USERS if len(u) > 5)]):
            dirty.append(f"{rel}: a local path or username inside a binary file. Strip its metadata.")
        package[name] = data
        continue
    if pathlib.Path(rel).suffix.lower() in PAGES | SCRIPTS | {".css", ".svg"}:
        text = rename_in_code(rel, text)
    package[name] = scrub(text, changes).encode("utf-8")
    if changes:
        changed[name] = changes

changes = collections.Counter()
head, opening, evidence, closing, tail = EVIDENCE_BLOCK.split(report)
embedded = {}
for href in json.loads(evidence):
    found = closure.locate("", href)
    if found in closure.files:
        embedded[renamed_ref("", href)] = package[RENAMED.get(found, found)].decode("utf-8")
head, tail = (scrub(HREF.sub(lambda m: m.group(1) + renamed_ref("", m.group(2)) + m.group(3), part), changes) for part in (head, tail))
if "claude:search" not in head:
    title = re.search(r"<title>(.*?)</title>", head, re.S)
    description = re.search(r'<meta name="description" content="([^"]*)"', head)
    summary = f'{title.group(1)}. {description.group(1) if description else ""} A head-to-head benchmark report styled as a fighting game: scroll through the rounds and open each contender\'s built pages, notes and verdicts inside the page.'
    head = head.replace(title.group(0), f'{title.group(0)}\n<meta name="claude:search" content="{summary}">', 1)
package["index.html"] = (head + opening + json.dumps(embedded, ensure_ascii=False).replace("<", "\\u003c") + closing + tail).encode("utf-8")
if changes:
    changed["index.html"] = changes

for name, data in package.items():
    for found in leftovers(name):
        dirty.append(f"{name}: {found!r} in the file name. Rename it in the showdown folder and rebuild.")
    try:
        dirty += [f"{name}: {found!r}" for found in leftovers(data.decode("utf-8"))]
    except UnicodeDecodeError:
        pass
if dirty:
    stop("local paths or usernames would remain:", dirty)

for name, data in package.items():
    target = OUT / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)

note("Scrubbed:", [f"{name}: {label} {found} → {new} ×{count}" for name, c in changed.items() for (label, found, new), count in c.items()])
note("Renamed .md to .txt:", [f"{len(RENAMED)} files"] if RENAMED else [])
note("Not in the showdown folder either, so equally broken in the original pages:", sorted(closure.missing))
note("Loaded from other sites; a Claude artifact blocks most hosts:", [f"{host} ({', '.join(sorted(files))})" for host, files in sorted(closure.hosts.items())])
note("Username left alone outside paths because it is an everyday word (pass --user to scrub it):", PATH_ONLY_USERS)
total = sum(map(len, package.values()))
print(f"{OUT} · {len(package)} files · {total / MIB:.1f} MiB", file=sys.stderr)
ordered = sorted(package, key=lambda name: (name != "index.html", name))
print(json.dumps({"files": [{"as": name, "path": str(OUT / name)} for name in ordered]}, indent=1, ensure_ascii=False))
