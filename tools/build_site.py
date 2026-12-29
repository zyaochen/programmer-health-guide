#!/usr/bin/env python3
"""Build the unified GitHub Pages site:

  site/           <- Interactive Health Workbench (workbench/)
  site/notes/     <- Public Notes / E-book built by MkDocs from book/
  site/<slug>/    <- Lightweight redirects from legacy /NN-slug/ URLs to /notes/NN-slug/

Also generates workbench/dining-data.json directly from
book/17-health-checklists-and-dining-reference.md so the 13-category dining-out
traffic-light dataset has a single source of truth.

Usage:
  python3 tools/build_site.py             # extract data + build full site/
  python3 tools/build_site.py --data-only # refresh workbench/dining-data.json only
  python3 tools/build_site.py --check     # verify dining-data.json matches book/17
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
BOOK_DIR = ROOT / "book"
BOOK_17 = BOOK_DIR / "17-health-checklists-and-dining-reference.md"
WORKBENCH_DIR = ROOT / "workbench"
DINING_JSON = WORKBENCH_DIR / "dining-data.json"
SITE_DIR = ROOT / "site"

CAT_HEADING = re.compile(r"^####\s+(\d+)\.\s+([^（(]+?)(?:[（(]([^）)]+)[）)])?\s*$")
LIGHT_MAP = {"绿": "green", "黄": "yellow", "红": "red"}


def extract_dining_data(md_path: Path = BOOK_17) -> dict[str, Any]:
    """Parse the 13-category dining-out traffic-light tables from book/17."""
    lines = md_path.read_text(encoding="utf-8").splitlines()
    categories: list[dict[str, Any]] = []
    items: list[dict[str, Any]] = []

    current_cat: dict[str, Any] | None = None
    in_section = False

    for raw in lines:
        line = raw.strip()
        if line.startswith("## 第 2 章"):
            in_section = True
            continue
        if in_section and line.startswith("## 第 3 章"):
            break
        if not in_section:
            continue

        m = CAT_HEADING.match(line)
        if m:
            cat_id = int(m.group(1))
            name = m.group(2).strip()
            meta = (m.group(3) or "").strip()
            current_cat = {
                "id": cat_id,
                "name": name,
                "meta": meta,
                "tip": "",
                "count": 0,
            }
            categories.append(current_cat)
            continue

        if current_cat is None:
            continue

        if line.startswith("口诀："):
            current_cat["tip"] = line[len("口诀：") :].strip()
            continue

        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 4 and cells[0] in LIGHT_MAP:
                light_zh = cells[0]
                items.append(
                    {
                        "categoryId": current_cat["id"],
                        "category": current_cat["name"],
                        "light": LIGHT_MAP[light_zh],
                        "lightZh": light_zh,
                        "name": cells[1],
                        "energy": cells[2],
                        "note": cells[3],
                    }
                )
                current_cat["count"] += 1

    if len(categories) != 13:
        raise ValueError(
            f"Expected 13 dining categories in {md_path.name}, found {len(categories)}"
        )
    if len(items) < 120:
        raise ValueError(
            f"Expected >=120 dining items in {md_path.name}, found {len(items)}"
        )

    return {
        "source": "book/17-health-checklists-and-dining-reference.md",
        "totalCategories": len(categories),
        "totalItems": len(items),
        "categories": categories,
        "items": items,
    }


def write_dining_json(target: Path = DINING_JSON, check_only: bool = False) -> bool:
    """Write or verify workbench/dining-data.json."""
    data = extract_dining_data()
    serialized = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if check_only:
        if not target.exists():
            print(f"MISSING {target}", file=sys.stderr)
            return False
        current = target.read_text(encoding="utf-8")
        if current != serialized:
            print(
                f"STALE {target} — run `python3 tools/build_site.py --data-only`",
                file=sys.stderr,
            )
            return False
        print(
            f"OK {target.relative_to(ROOT)} "
            f"({data['totalCategories']} categories, {data['totalItems']} items)"
        )
        return True

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(serialized, encoding="utf-8")
    print(
        f"WROTE {target.relative_to(ROOT)} "
        f"({data['totalCategories']} categories, {data['totalItems']} items)"
    )
    return True


def _write_legacy_redirects(site_dir: Path) -> int:
    """Create lightweight redirects for /NN-slug/ -> ../notes/NN-slug/."""
    count = 0
    for md in sorted(BOOK_DIR.glob("[0-9][0-9]-*.md")):
        slug = md.stem
        dest = site_dir / slug
        dest.mkdir(parents=True, exist_ok=True)
        target_rel = f"../notes/{slug}/"
        html = (
            "<!doctype html>\n"
            '<html lang="zh-CN">\n'
            "<head>\n"
            '  <meta charset="utf-8">\n'
            f'  <meta http-equiv="refresh" content="0; url={target_rel}">\n'
            f'  <link rel="canonical" href="{target_rel}">\n'
            "  <title>正在跳转到公开笔记…</title>\n"
            "</head>\n"
            "<body>\n"
            f'  <p>页面已移至 <a href="{target_rel}">公开笔记</a>。</p>\n'
            "</body>\n"
            "</html>\n"
        )
        (dest / "index.html").write_text(html, encoding="utf-8")
        count += 1
    return count


def build_site(site_dir: Path = SITE_DIR) -> None:
    """Build the unified site (workbench at / + MkDocs notes at /notes/)."""
    write_dining_json(check_only=False)

    if site_dir.exists():
        shutil.rmtree(site_dir)
    site_dir.mkdir(parents=True, exist_ok=True)

    notes_dir = site_dir / "notes"
    env = os.environ.copy()
    env["NO_MKDOCS_2_WARNING"] = "1"
    cmd = [
        sys.executable,
        "-m",
        "mkdocs",
        "build",
        "--strict",
        "-d",
        str(notes_dir),
    ]
    subprocess.run(cmd, cwd=ROOT, env=env, check=True)

    for asset in ("index.html", "app.css", "calc.js", "app.js", "dining-data.json"):
        src = WORKBENCH_DIR / asset
        if not src.exists():
            raise FileNotFoundError(f"Missing workbench asset: {src}")
        shutil.copy2(src, site_dir / asset)

    n_redir = _write_legacy_redirects(site_dir)
    print(f"BUILT {site_dir} (workbench at /, notes at /notes/, {n_redir} redirects)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data-only",
        action="store_true",
        help="only extract workbench/dining-data.json from book/17",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify workbench/dining-data.json is up to date",
    )
    parser.add_argument(
        "--site-dir",
        type=Path,
        default=SITE_DIR,
        help="output directory (default: site/)",
    )
    args = parser.parse_args(argv)

    if args.check:
        return 0 if write_dining_json(check_only=True) else 1
    if args.data_only:
        write_dining_json(check_only=False)
        return 0
    build_site(args.site_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
