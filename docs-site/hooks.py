"""MkDocs hooks for the online edition of the book.

The Markdown is written for GitHub, so a few things are adapted at build time;
the source files are never changed.

- nav: built from the chapter headings ("PREFIX-NN｜stage｜title" or "part NN｜title"),
  grouped by stage, or by sub-directory (extra.nav_sections) when chapters live in folders.
  extra.nav_stages ({stage: section name}) collects every chapter of a stage into one
  section, for series whose numbering interleaves stages.
- math: GitHub's inline $`...`$ becomes \\( ... \\) for pymdownx.arithmatex.
- blank lines: GitHub starts a list or table right after a paragraph line;
  Python-Markdown needs a blank line first, so one is inserted.
- links: relative Markdown and HTML links that leave the site (code folders, scripts,
  labs) point to the file on GitHub instead of a missing page.
- search: the lunr bundled in the search worker keys TokenSet states as label + child id
  with no delimiter, so a digit label can merge two different states; on a large index
  some queries then throw. A delimiter is added after the id in the built worker.
"""

import os
import re
from pathlib import Path
from urllib.parse import unquote

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
CODE_SPAN = re.compile(r"(`+)(?:.+?)\1")
LINK = re.compile(
    r"(!?\[(?:[^\[\]]|\[[^\]]*\])*\]\()(<[^>]+>|[^)\s]+)((?:\s+\"[^\"]*\")?\))"
)
BLOCK_START = re.compile(r"^(?:[-*+]|\d{1,3}[.)])\s+\S|^\|")
NUMBER = re.compile(r"(\d+)\s*$")
HTML_LINK = re.compile(r"(\b(?:href|src)=\")([^\"]+)(\")")
QUOTE = re.compile(r"^((?:\s{0,3}>\s?)*)(.*)$")


def _heading(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def _label(title):
    """Return (sidebar label, stage) for a chapter heading."""
    parts = [p.strip() for p in title.split("｜")]
    if len(parts) == 3:
        prefix, stage, text = parts
    elif len(parts) == 2:
        prefix, text = parts
        stage = None
    else:
        return title, None
    no = NUMBER.search(prefix)
    short = text.split("：")[0] if len(text) > 20 else text
    return (f"{no.group(1)} {short}" if no else short), stage


def _chapters(docs, folder=""):
    """Numbered chapters of one folder grouped by stage: [(stage, [{label: path}])]."""
    groups = []
    for md in sorted((docs / folder).glob("[0-9]*.md")):
        label, stage = _label(_heading(md))
        rel = f"{folder}/{md.name}" if folder else md.name
        if not groups or groups[-1][0] != stage:
            groups.append((stage, []))
        groups[-1][1].append({label: rel})
    return groups


def on_config(config):
    docs = Path(config["docs_dir"])
    index = next(n for n in ("index.md", "README.md") if (docs / n).exists())
    label, _ = _label(_heading(docs / index))
    nav = [{label if label[:1].isdigit() else "首页": index}]
    sections = config["extra"].get("nav_sections")
    if sections:
        for folder, name in sections.items():
            pages = [p for _, group in _chapters(docs, folder) for p in group]
            nav.append({name: pages})
    elif config["extra"].get("nav_stages"):
        by_stage = {}
        for stage, pages in _chapters(docs):
            by_stage.setdefault(stage, []).extend(pages)
        for stage, name in config["extra"]["nav_stages"].items():
            nav.append({name: by_stage.pop(stage)})
        if by_stage:
            raise ValueError(
                f"chapters with a stage missing from extra.nav_stages: {sorted(by_stage)}"
            )
    else:
        for stage, pages in _chapters(docs):
            nav.append({stage: pages} if stage else pages[0])
    config["nav"] = nav
    return config


def _outbound(target, page, config, files):
    """GitHub URL for a relative link that does not resolve inside the site, else None."""
    if target.startswith("<"):
        target = target[1:-1]
    if re.match(r"^[a-z][a-z0-9+.-]*:|^#|^/", target, re.IGNORECASE):
        return None
    path, _, anchor = target.partition("#")
    rel = os.path.normpath(
        os.path.join(os.path.dirname(page.file.src_uri), unquote(path))
    )
    if not rel.startswith("..") and files.get_file_from_path(rel.replace(os.sep, "/")):
        return None
    root = Path(config["config_file_path"]).parent
    repo_path = os.path.normpath(
        os.path.join(config["extra"].get("repo_prefix", ""), rel)
    )
    if repo_path.startswith("..") or not (root / repo_path).exists():
        return None
    kind = "tree" if (root / repo_path).is_dir() else "blob"
    branch = config["extra"].get("repo_branch", "main")
    url = f"{config['repo_url'].rstrip('/')}/{kind}/{branch}/{repo_path}"
    return url + (f"#{anchor}" if anchor else "")


def _inline(text, page, config, files):
    """Rewrite links that do not start inside a code span; a code span wrapped in $...$ is math."""
    for pattern in (LINK, HTML_LINK):
        code = [m.span() for m in CODE_SPAN.finditer(text)]

        def repl(m, code=code):
            if any(start <= m.start() < end for start, end in code):
                return m.group(0)
            url = _outbound(m.group(2), page, config, files)
            return f"{m.group(1)}{url}{m.group(3)}" if url else m.group(0)

        text = pattern.sub(repl, text)
    out, last = [], 0
    for span in CODE_SPAN.finditer(text):
        start, end = span.start(), span.end()
        if (
            len(span.group(1)) == 1
            and text[start - 1 : start] == "$"
            and text[end : end + 1] == "$"
        ):
            out.append(text[last : start - 1])
            out.append("\\(" + text[start + 1 : end - 1] + "\\)")
            last = end + 1
    out.append(text[last:])
    return "".join(out)


def on_page_markdown(markdown, page, config, files):
    out, fence, prev = [], None, ""
    for line in markdown.split("\n"):
        m = FENCE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            out.append(line)
            prev = line
            continue
        if m:
            fence = m.group(1)
            out.append(line)
            prev = line
            continue
        line = _inline(line, page, config, files)
        quote, body = QUOTE.match(line).groups()
        prev_quote, prev_body = QUOTE.match(prev).groups()
        if (
            BLOCK_START.match(body)
            and quote.replace(" ", "") == prev_quote.replace(" ", "")
            and prev_body.strip()
            and not BLOCK_START.match(prev_body)
            and not prev_body.startswith((" ", "\t", "#"))
        ):
            out.append(quote.rstrip())
        out.append(line)
        prev = line
    return "\n".join(out)


LUNR_KEY = "e=e+s+o.id}return e"


def _patch_lunr(js):
    """Add a delimiter after the child id in lunr's TokenSet key; raise if the code moved."""
    if js.count(LUNR_KEY) != 1:
        raise ValueError(
            "lunr TokenSet.toString not found in the search worker; recheck the patch"
        )
    return js.replace(LUNR_KEY, 'e=e+s+o.id+"|"}return e')


def on_post_build(config):
    workers = list(
        Path(config["site_dir"], "assets", "javascripts", "workers").glob("search.*.js")
    )
    if not workers:
        raise ValueError("search worker not found")
    for path in workers:
        path.write_text(_patch_lunr(path.read_text(encoding="utf-8")), encoding="utf-8")


# Map each chapter prefix (01..18) to its paired Workbench tab and label.
CHAPTER_WORKBENCH_TOOL = {
    "01": ("diet", "热量预算与代谢计算"),
    "02": ("diet", "热量与蛋白预算"),
    "03": ("diet", "13 类外食红绿灯与大餐拆解"),
    "04": ("checkup", "体检单与代谢四高初筛"),
    "05": ("sleep", "咖啡与睡眠窗口"),
    "06": ("sleep", "咖啡因半衰期曲线"),
    "07": ("sleep", "社会时差与值班睡眠窗口"),
    "08": ("cardio", "运动心率分区与消耗换算"),
    "09": ("cardio", "运动心率与热量换算"),
    "10": ("ergo", "颈椎负荷与工位尺寸"),
    "11": ("ergo", "工位桌椅与屏幕几何计算"),
    "12": ("ergo", "耳机声压安全剂量 (NIOSH/WHO)"),
    "13": ("mental", "HRV 基线与情绪自筛"),
    "14": ("mental", "个人 HRV 基线对照"),
    "15": ("mental", "PHQ-9 / GAD-7 匿名本地自筛"),
    "16": ("checkup", "体检单初筛 (eGFR / 血脂 / FIB-4)"),
    "17": ("diet", "13 类 122 项外食红绿灯速查"),
    "18": ("checkup", "交互工作台（网页版计算器）"),
}

H1_PREFIX = re.compile(r"(<h1[^>]*>)\s*[A-Z]+-(\d{2})｜([^｜<]+)｜")
H2_RUNBOOK = re.compile(r"(<h2[^>]*>第\s*6\s*章\s*·\s*)Runbook([：:])")


def _workbench_bar(src_uri):
    """Build a lightweight bidirectional navigation bar linking back to the Workbench."""
    name = Path(src_uri).name
    is_index = name in ("README.md", "index.md")
    root_rel = "../" if is_index else "../../"

    m = re.match(r"^(\d{2})-", name)
    if m and m.group(1) in CHAPTER_WORKBENCH_TOOL:
        tab, label = CHAPTER_WORKBENCH_TOOL[m.group(1)]
        right = (
            f'<a class="wb-cta" href="{root_rel}#{tab}">打开对应网页工具：{label} →</a>'
        )
    else:
        right = (
            '<span class="wb-pills">'
            f'<a href="{root_rel}#checkup">体检初筛</a>'
            f'<a href="{root_rel}#sleep">咖啡与睡眠</a>'
            f'<a href="{root_rel}#diet">外食红绿灯</a>'
            f'<a href="{root_rel}#ergo">工位与耳机</a>'
            f'<a href="{root_rel}#cardio">心率分区</a>'
            f'<a href="{root_rel}#mental">情绪自筛</a>'
            "</span>"
        )

    return (
        '<div class="workbench-bar">'
        f'<a class="wb-back" href="{root_rel}">← 交互工作台</a>'
        f"{right}"
        "</div>\n"
    )


def on_page_content(html, page, config, files):
    """Clean rendered headings and prepend the bidirectional workbench link bar."""

    def _clean_h1(m):
        tag, num, stage = m.group(1), m.group(2), m.group(3).strip()
        kicker = (
            "公开笔记 · 总览" if num == "00" else f"公开笔记 · {stage} · 第 {num} 篇"
        )
        return f'<p class="note-kicker">{kicker}</p>\n{tag}'

    html = H1_PREFIX.sub(_clean_h1, html, count=1)
    html = H2_RUNBOOK.sub(r"\1自查清单\2", html)
    return _workbench_bar(page.file.src_uri) + html
