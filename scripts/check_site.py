"""Checks the site repo and its built output for credit, provenance and privacy rules.

Usage: python3 scripts/check_site.py REPO_DIR SITE_DIR
Each check returns the offending paths; an empty list means it passed.
"""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

FOOTER_SENTENCE = (
    "Built from the open-source AR4 MK5 design by Annin Robotics, used under the "
    "Annin Robotics Open Source Non-Commercial License. This project is not "
    "affiliated with or endorsed by Annin Robotics."
)
OWNER = "Ajitesh Sandhu"
DRAFT_BANNER = "DRAFT: not yet checked on the arm. Do not follow these steps."
CAD_SUFFIXES = {".stl", ".step", ".stp"}
SKIP_DIRS = {"vendor", "_site", ".git", ".jekyll-cache", ".bundle", ".superpowers"}
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
VIDEO_SUFFIXES = {".mp4", ".webm"}
KB, MB = 1024, 1024 * 1024
IMAGE_LIMIT, VIDEO_LIMIT, ASSETS_LIMIT = 400 * KB, 6 * MB, 25 * MB


def _files(root: Path):
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if p.is_file() and not (set(rel.parts) & SKIP_DIRS):
            yield p, rel.as_posix()


def _assets(repo: Path):
    assets = repo / "assets"
    if not assets.is_dir():
        return []
    return [(p, rel) for p, rel in _files(repo)
            if rel.startswith("assets/") and rel != "assets/provenance.csv"]


def _pages(site: Path):
    return [(rel, p.read_text(errors="replace")) for p, rel in _files(site) if p.suffix == ".html"]


def cad_files(repo: Path) -> list[str]:
    return [rel for p, rel in _files(repo) if p.suffix.lower() in CAD_SUFFIXES]


def unlisted_assets(repo: Path) -> list[str]:
    owners = {}
    prov = repo / "assets" / "provenance.csv"
    if prov.is_file():
        with prov.open(newline="") as f:
            for row in csv.DictReader(f):
                owners[row["path"].strip()] = row["owner"].strip()
    return [rel for _, rel in _assets(repo) if owners.get(rel) != OWNER]


def metadata(repo: Path) -> list[str]:
    bad = []
    for p, rel in _assets(repo):
        suffix = p.suffix.lower()
        try:
            if suffix in IMAGE_SUFFIXES:
                out = subprocess.run(["identify", "-format", "%[EXIF:*]", str(p)],
                                     capture_output=True, text=True).stdout
                if out.strip():
                    bad.append(rel)
            elif suffix in VIDEO_SUFFIXES:
                out = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format_tags",
                                      "-of", "json", str(p)], capture_output=True, text=True).stdout
                tags = json.loads(out or "{}").get("format", {}).get("tags", {})
                if any("location" in k.lower() for k in tags):
                    bad.append(rel)
        except FileNotFoundError as e:
            bad.append(f"{rel} ({Path(str(e.filename or e.args[0])).name}-missing)")
    return bad


def oversized(repo: Path) -> list[str]:
    bad, total = [], 0
    for p, rel in _assets(repo):
        size = p.stat().st_size
        total += size
        suffix = p.suffix.lower()
        if (suffix in IMAGE_SUFFIXES and size > IMAGE_LIMIT) or (suffix in VIDEO_SUFFIXES and size > VIDEO_LIMIT):
            bad.append(rel)
    if total > ASSETS_LIMIT:
        bad.append(f"assets/ total {total // MB} MB")
    return bad


def _visible_text(html: str) -> str:
    return " ".join(re.sub(r"<[^>]+>", " ", html).split()).replace(" ,", ",").replace(" .", ".")


def missing_footer(site: Path) -> list[str]:
    return [rel for rel, html in _pages(site) if FOOTER_SENTENCE not in _visible_text(html)]


def confirm_markers(site: Path) -> list[str]:
    return [rel for rel, html in _pages(site) if "CONFIRM:" in html]


def draft_pages(site: Path) -> list[str]:
    return [rel for rel, html in _pages(site) if DRAFT_BANNER in _visible_text(html)]


def forbidden_links(site: Path) -> list[str]:
    return [rel for rel, html in _pages(site) if "AR4-MK5-Custom" in html]


def bad_video_tags(site: Path) -> list[str]:
    bad = []
    for rel, html in _pages(site):
        for chunk in html.split("<video")[1:]:
            tag = chunk.split(">", 1)[0]
            if not all(a in tag for a in ("muted", "playsinline", "poster=")):
                bad.append(rel)
                break
    return bad


def main(repo: Path, site: Path) -> int:
    checks = [(f, repo) for f in (cad_files, unlisted_assets, metadata, oversized)]
    checks += [(f, site) for f in (missing_footer, confirm_markers, draft_pages, forbidden_links, bad_video_tags)]
    failed = False
    for check, root in checks:
        for path in check(root):
            print(f"FAIL {check.__name__}: {path}")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
