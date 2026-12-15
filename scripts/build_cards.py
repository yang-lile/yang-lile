"""Draw the README cards and recolor the README from one Material palette.

    python3 scripts/build_cards.py                    redraw with the current palette
    python3 scripts/build_cards.py "Vibrant 2025"     switch to a palette
    python3 scripts/build_cards.py --random           switch to a random other palette

Palettes live in material-theme/palettes.json; edit PROJECTS to change the cards.
"""
import json
import pathlib
import random
import re
import sys
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
README = ROOT / "README.md"
PALETTES = ROOT / "material-theme/palettes.json"
MARK = re.compile(r"<!-- palette: (.+?) -->")
FONT = "system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif"

# name: (two English lines, one Chinese line, tech stack)
PROJECTS = {
    "flutter_lua_bridge": (
        ("Typed, synchronous Dart ↔ Lua bridge for Flutter,", "with Lua compiled from source."),
        "Flutter 的 Dart ↔ Lua 类型安全桥接库",
        ("Dart", "Lua / Teal", "C", "FFI", "build_runner"),
    ),
    "lua_studio": (
        ("Write, run and package Lua apps as APKs", "right on an Android phone. Beta."),
        "在安卓手机上编写、运行并打包 Lua 应用",
        ("Flutter", "Dart", "Lua", "Kotlin"),
    ),
    "memes_manager": (
        ("Collect, organize and share memes", "on mobile, web and Windows."),
        "收纳、整理和分享表情包",
        ("Flutter", "Riverpod", "Hooks", "Freezed"),
    ),
    "flutter_assistant": (
        ("A hands-on gallery for learning", "Flutter widgets and packages."),
        "Flutter 组件与常用包的学习示例集",
        ("Flutter", "Dart", "Material"),
    ),
    "see_it_later": (
        ("Minimal self-hosted read-it-later service:", "one Go binary and one SQLite file."),
        "极简自托管「稍后再看」服务",
        ("Go", "SQLite", "JavaScript", "Docker"),
    ),
    "riverpod": (
        ("Simplified Chinese translation", "of the Riverpod documentation."),
        "维护 Riverpod 官网的简体中文翻译",
        ("Flutter", "Dart", "Docs", "i18n"),
    ),
}


def project(name, lines, zh, stack, c):
    chips, x = "", 26
    for i, tag in enumerate(stack):
        role = "primaryContainer" if i == 0 else "secondaryContainer"
        w = round(len(tag) * 7.2 + 24)
        chips += (
            f'<rect x="{x}" y="132" width="{w}" height="28" rx="14" fill="{c[role]}"/>'
            f'<text x="{x + w / 2}" y="150.5" font-size="12.5" font-weight="600" text-anchor="middle" '
            f'fill="{c["on" + role[0].upper() + role[1:]]}">{escape(tag)}</text>'
        )
        x += w + 6
    desc = "".join(
        f'<text x="26" y="{70 + i * 20}" font-size="14.5" font-weight="500" fill="{c["onSurface"]}">{escape(s)}</text>'
        for i, s in enumerate(lines)
    )
    desc += f'<text x="26" y="113" font-size="12.5" fill="{c["onSurfaceVariant"]}">{escape(zh)}</text>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 182" role="img" aria-label="{name}">'
        f'<rect width="420" height="182" rx="32" fill="{c["surfaceContainer"]}"/><g font-family="{FONT}">'
        f'<text x="26" y="42" font-size="21" font-weight="800" fill="{c["primary"]}">{name}</text>{desc}{chips}</g></svg>\n'
    )


def eplab(c):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 150" role="img" aria-label="Elegant Practice Laboratory, eplab.top">'
        f'<rect width="1200" height="150" rx="56" fill="{c["secondaryContainer"]}"/><g font-family="{FONT}">'
        f'<text x="72" y="60" font-size="37" font-weight="800" fill="{c["onSecondaryContainer"]}">Elegant Practice Laboratory</text>'
        f'<text x="72" y="93" font-size="21" font-weight="500" fill="{c["onSecondaryContainer"]}">Flutter best practices, code conventions and open source</text>'
        f'<text x="72" y="122" font-size="18" fill="{c["onSecondaryContainer"]}">优雅实践实验室 · Flutter 最佳实践、代码规范与开源共建</text>'
        f'<rect x="902" y="41" width="226" height="68" rx="34" fill="{c["primary"]}"/>'
        f'<text x="1015" y="84" font-size="26" font-weight="700" text-anchor="middle" fill="{c["onPrimary"]}">eplab.top →</text></g></svg>\n'
    )


def wave(levels, start, fill):
    """One wave layer; levels are (left, dip, middle, right) heights, looped."""
    d = [f"M0 300V{a}Q300 {b} 600 {m}T1200 {r}V300Z" for a, b, m, r in (*levels, levels[0])]
    return (
        f'<path d="{d[0]}" fill="{fill}"><animate attributeName="d" dur="20s" begin="{start}s" '
        f'repeatCount="indefinite" values="{";".join(d)}"/></path>'
    )


def banner(c):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" role="img" aria-label="lilua: a developer, but make it Flutter">'
        f'<clipPath id="r"><rect width="1200" height="300" rx="64"/></clipPath><g clip-path="url(#r)">'
        f'<rect width="1200" height="300" fill="{c["primaryContainer"]}"/>'
        + wave(((250, 216, 252, 228), (228, 272, 240, 258), (258, 226, 234, 252)), 0, c["tertiaryContainer"])
        + wave(((282, 240, 272, 288), (258, 300, 276, 250), (286, 262, 256, 280)), -10, c["onPrimaryContainer"])
        + f'</g><g font-family="{FONT}" text-anchor="middle" fill="{c["onPrimaryContainer"]}">'
        '<text x="600" y="118" font-size="112" font-weight="900" letter-spacing="-3">lilua</text>'
        '<text x="600" y="166" font-size="32" font-weight="700">A developer, but make it Flutter</text>'
        '<text x="600" y="200" font-size="21" font-weight="600">码农，但是 Flutter</text></g></svg>\n'
    )


def build(c):
    """All cards for one palette: {file stem: svg}."""
    cards = {"banner": banner(c), "eplab": eplab(c)}
    cards.update((repo, project(repo, text, zh, tags, c)) for repo, (text, zh, tags) in PROJECTS.items())
    return cards


def recolor(text, name, palette):
    """Point the stats cards and badges in the README at the palette."""

    def stats(match):
        c = palette["dark" if match[0].startswith("srcset") else "light"]
        url = match[0]
        for param, role in {
            "bg_color": "surfaceContainer",
            "title_color": "primary",
            "text_color": "onSurface",
            "icon_color": "tertiary",
            "ring_color": "primary",
        }.items():
            url = re.sub(rf"(?<={param}=)\w{{6}}", c[role][1:], url)
        return url

    badge = palette["light"]["primary"][1:]
    text = re.sub(r'(?:srcset|src)="https://github-readme-stats[^"]+"', stats, text)
    text = re.sub(r"(?<=badge/Bilibili-)\w{6}", badge, text)
    text = re.sub(r"(komarev\.com/ghpvc/[^\"]*?&color=)\w{6}", rf"\g<1>{badge}", text)
    return MARK.sub(f"<!-- palette: {name} -->", text)


def main():
    palettes = json.loads(PALETTES.read_text(encoding="utf-8"))["palettes"]
    text = README.read_text(encoding="utf-8")
    current = MARK.search(text)[1]
    name = sys.argv[1] if len(sys.argv) > 1 else current
    if name == "--random":
        name = random.choice([p for p in palettes if p != current])
    if name not in palettes:
        sys.exit(f"Unknown palette {name!r}; choose from: {', '.join(palettes)}")
    for mode in ("light", "dark"):
        for stem, svg in build(palettes[name][mode]).items():
            (OUT / f"{stem}-{mode}.svg").write_text(svg, encoding="utf-8")
    README.write_text(recolor(text, name, palettes[name]), encoding="utf-8")
    print(name)


if __name__ == "__main__":
    main()
