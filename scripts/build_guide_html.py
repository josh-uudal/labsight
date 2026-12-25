"""Build an HTML copy of a Markdown guide, where hovering a glossary term shows its meaning.

Usage:
    python build_guide_html.py GUIDE.md             # writes GUIDE.html next to it
    python build_guide_html.py GUIDE.md out.html

The terms come from the guide's "## Glossary" section, a two-column table:

    | Term | Meaning |
    |---|---|
    | `--mount=type=cache` | Keeps a folder between builds, outside the image's layers |

Every place the term appears is marked, including inside code blocks. The Markdown file
stays the source; rebuild the HTML after editing it. Needs markdown-it-py.
"""

import html
import json
import re
import sys
from datetime import date
from pathlib import Path

from markdown_it import MarkdownIt

MD = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])

# Terms aren't marked inside these: a link already goes somewhere, and headings stay plain.
SKIP_TAGS = {"a", "h1", "h2", "h3", "h4", "h5", "h6", "summary"}
VOID_TAGS = {"br", "hr", "img", "input", "meta", "link", "wbr"}


def split_glossary(text):
    """Return (before, glossary section, after). The section runs to the next ## heading."""
    match = re.search(r"^##[ \t]+Glossary\b.*$", text, re.M | re.I)
    if not match:
        return text, "", ""
    end = re.search(r"^##?[ \t]", text[match.end():], re.M)
    stop = match.end() + end.start() if end else len(text)
    return text[:match.start()], text[match.start():stop], text[stop:]


def parse_glossary(section):
    """Read (term, meaning) pairs from the section's table."""
    terms = []
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not line.lstrip().startswith("|"):
            continue
        term, meaning = cells[0], "|".join(cells[1:]).strip()
        if set(term) <= set("-: ") or term.lower() == "term":
            continue  # the separator row or the header
        terms.append((term.strip("`").strip(), meaning))
    return terms


def term_pattern(terms):
    """One regex for every term, longest first, so `--mount=type=cache` beats `--mount`."""
    forms = sorted({html.escape(t, quote=False).replace('"', "&quot;") for t, _ in terms}, key=len, reverse=True)
    if not forms:
        return None
    return re.compile(r"(?<![\w-])(" + "|".join(re.escape(f) for f in forms) + r")(?![\w-])")


def mark_terms(rendered, pattern, index):
    """Wrap each term in the text parts of the HTML, leaving tags and skipped elements alone."""
    if pattern is None:
        return rendered
    out, stack = [], []
    for part in re.split(r"(<[^>]+>)", rendered):
        if part.startswith("<"):
            tag = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            name = tag.group(1).lower() if tag else ""
            if part.startswith("</"):
                if name in stack:
                    del stack[len(stack) - 1 - stack[::-1].index(name):]
            elif name and name not in VOID_TAGS and not part.endswith("/>"):
                stack.append(name)
            out.append(part)
        elif part and not SKIP_TAGS.intersection(stack):
            out.append(pattern.sub(
                lambda m: f'<span class="term" tabindex="0" data-term="{index[m.group(1)]}">{m.group(1)}</span>',
                part))
        else:
            out.append(part)
    return "".join(out)


def slug(text):
    """GitHub-style heading ids, so links like (#step-2-build-the-image) keep working."""
    text = re.sub(r"<[^>]+>", "", html.unescape(text)).strip().lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", text))


def add_heading_ids(rendered):
    seen = {}

    def repl(m):
        base = slug(m.group(2))
        n = seen.get(base, 0)
        seen[base] = n + 1
        return f'<h{m.group(1)} id="{base if n == 0 else f"{base}-{n}"}">{m.group(2)}</h{m.group(1)}>'

    return re.sub(r"<h([1-6])>(.*?)</h\1>", repl, rendered, flags=re.S)


def add_checkboxes(rendered):
    """`- [ ]` and `- [x]` become checkboxes the reader can tick."""
    return re.sub(r"<li>(<p>)?\[([ xX])\]\s",
                  lambda m: f'<li class="task">{m.group(1) or ""}<input type="checkbox"'
                            f'{" checked" if m.group(2) != " " else ""}> ',
                  rendered)


def build(src, out):
    text = Path(src).read_text(encoding="utf-8")
    before, section, after = split_glossary(text)
    terms = parse_glossary(section)
    index = {html.escape(t, quote=False).replace('"', "&quot;"): i for i, (t, _) in enumerate(terms)}
    pattern = term_pattern(terms)

    body = (mark_terms(MD.render(before), pattern, index) + MD.render(section)
            + mark_terms(MD.render(after), pattern, index))
    body = add_checkboxes(add_heading_ids(body))

    title_match = re.search(r"^#\s+(.+)$", text, re.M)
    title = title_match.group(1).strip() if title_match else Path(src).stem
    title = re.sub(r"[`*_]", "", title)
    meanings = json.dumps([{"term": t, "html": MD.renderInline(m)} for t, m in terms]).replace("</", "<\\/")
    note = (f"Hover or tap a <span class=\"term-sample\">dotted term</span> for its meaning. "
            if terms else "")
    note += f"Built from <code>{html.escape(Path(src).name)}</code> on {date.today().isoformat()}."

    page = PAGE.format(title=html.escape(title), note=note, body=body, meanings=meanings)
    Path(out).write_text(page, encoding="utf-8")
    return len(terms)


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root {{
  --bg: #ffffff; --text: #1f1f1f; --muted: #6b6b6b; --line: #e3e3e3; --panel: #f4f4f4;
  --code-bg: #f6f6f6; --accent: #e2531f; --link: #1f5fbf; --tip-bg: #1f1f1f; --tip-text: #ffffff;
  --term-line: #e2531f;
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    --bg: #161616; --text: #e8e8e8; --muted: #a0a0a0; --line: #333333; --panel: #222222;
    --code-bg: #1e1e1e; --accent: #f07a4a; --link: #7fb0ff; --tip-bg: #f2f2f2; --tip-text: #161616;
    --term-line: #f07a4a;
  }}
}}
:root[data-theme="dark"] {{
  --bg: #161616; --text: #e8e8e8; --muted: #a0a0a0; --line: #333333; --panel: #222222;
  --code-bg: #1e1e1e; --accent: #f07a4a; --link: #7fb0ff; --tip-bg: #f2f2f2; --tip-text: #161616;
  --term-line: #f07a4a;
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0; background: var(--bg); color: var(--text);
  font: 16px/1.6 "Segoe UI", system-ui, -apple-system, sans-serif;
}}
main {{ max-width: 820px; margin: 0 auto; padding: 32px 16px 80px; }}
.note {{ color: var(--muted); font-size: 14px; border-bottom: 1px solid var(--line); padding-bottom: 12px; }}
h1 {{ font-size: 30px; line-height: 1.25; margin: 8px 0 16px; }}
h2 {{ font-size: 22px; margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--line); }}
h3 {{ font-size: 18px; margin-top: 28px; }}
a {{ color: var(--link); }}
code, pre {{ font-family: Consolas, "Cascadia Mono", ui-monospace, monospace; font-size: 14px; }}
:not(pre) > code {{ background: var(--code-bg); padding: 1px 5px; border-radius: 4px; }}
.code {{ position: relative; margin: 16px 0; }}
pre {{
  margin: 0; background: var(--code-bg); border: 1px solid var(--line); border-radius: 6px;
  padding: 36px 16px 14px; overflow-x: auto; line-height: 1.5;  /* top: room for the Copy button */
}}
.code .copy {{
  position: absolute; top: 6px; right: 6px; font: 12px "Segoe UI", system-ui, sans-serif;
  background: var(--bg); color: var(--muted); border: 1px solid var(--line); border-radius: 4px;
  padding: 2px 8px; cursor: pointer;
}}
table {{ display: block; overflow-x: auto; border-collapse: collapse; margin: 16px 0; font-size: 15px; }}
th, td {{ border: 1px solid var(--line); padding: 6px 10px; text-align: left; vertical-align: top; }}
th {{ background: var(--panel); }}
blockquote {{ margin: 16px 0; padding: 4px 16px; background: var(--panel); border-left: 4px solid var(--accent); }}
details {{ margin: 12px 0; padding: 8px 14px; border: 1px solid var(--line); border-radius: 6px; }}
summary {{ cursor: pointer; color: var(--muted); font-weight: 600; list-style: none; }}
summary::-webkit-details-marker {{ display: none; }}  /* guides write their own ▶ */
details[open] summary {{ margin-bottom: 8px; }}
li.task {{ list-style: none; margin-left: -1.2em; }}
li.task input {{ margin-right: 6px; }}
.term, .term-sample {{ border-bottom: 1.5px dotted var(--term-line); cursor: help; }}
.term:focus {{ outline: 2px solid var(--term-line); outline-offset: 1px; }}
#tip {{
  position: fixed; z-index: 10; max-width: min(360px, calc(100vw - 32px)); padding: 8px 12px;
  background: var(--tip-bg); color: var(--tip-text); border-radius: 6px; font-size: 14px;
  line-height: 1.45; box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25); pointer-events: none; display: none;
}}
#tip b {{ display: block; margin-bottom: 2px; }}
#tip code {{ background: none; padding: 0; color: inherit; }}
</style>
</head>
<body>
<main>
<p class="note">{note}</p>
{body}
</main>
<div id="tip" role="tooltip"></div>
<script>
const MEANINGS = {meanings};
const STORE = "guide-checks:" + location.pathname;
const tip = document.getElementById("tip");

function show(el) {{
  const m = MEANINGS[el.dataset.term];
  if (!m) return;
  tip.innerHTML = "<b></b>" + m.html;
  tip.querySelector("b").textContent = m.term;
  tip.style.display = "block";
  const r = el.getBoundingClientRect();
  const w = tip.offsetWidth, h = tip.offsetHeight;
  let left = Math.min(Math.max(16, r.left), window.innerWidth - w - 16);
  let top = r.bottom + 6;
  if (top + h > window.innerHeight - 8) top = r.top - h - 6;
  tip.style.left = left + "px";
  tip.style.top = top + "px";
}}
function hide() {{ tip.style.display = "none"; }}

document.querySelectorAll(".term").forEach(el => {{
  el.addEventListener("mouseenter", () => show(el));
  el.addEventListener("mouseleave", hide);
  el.addEventListener("focus", () => show(el));
  el.addEventListener("blur", hide);
  el.addEventListener("click", e => {{ e.stopPropagation(); tip.style.display === "block" ? hide() : show(el); }});
}});
document.addEventListener("click", hide);
document.addEventListener("keydown", e => {{ if (e.key === "Escape") hide(); }});
window.addEventListener("scroll", hide, {{ passive: true }});

document.querySelectorAll("pre").forEach(pre => {{
  const btn = document.createElement("button");
  btn.className = "copy";
  btn.textContent = "Copy";
  btn.addEventListener("click", async () => {{
    const code = pre.querySelector("code") || pre;
    try {{
      await navigator.clipboard.writeText(code.innerText);
      btn.textContent = "Copied";
    }} catch (e) {{
      btn.textContent = "Select and copy";
    }}
    setTimeout(() => (btn.textContent = "Copy"), 1500);
  }});
  const box = document.createElement("div");  // outside the pre, so it stays put when code scrolls
  box.className = "code";
  pre.replaceWith(box);
  box.append(pre, btn);
}});

// Ticked boxes are remembered in this browser only.
const boxes = [...document.querySelectorAll("li.task input")];
let saved = [];
try {{ saved = JSON.parse(localStorage.getItem(STORE) || "[]"); }} catch (e) {{}}
boxes.forEach((box, i) => {{
  if (saved[i] !== undefined) box.checked = saved[i];
  box.addEventListener("change", () => {{
    try {{ localStorage.setItem(STORE, JSON.stringify(boxes.map(b => b.checked))); }} catch (e) {{}}
  }});
}});
</script>
</body>
</html>
"""


def main(argv):
    if len(argv) not in (2, 3):
        sys.exit(__doc__)
    src = argv[1]
    out = argv[2] if len(argv) == 3 else str(Path(src).with_suffix(".html"))
    count = build(src, out)
    print(f"Wrote {out} ({count} glossary terms)")


if __name__ == "__main__":
    main(sys.argv)
