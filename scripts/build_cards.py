"""Draw the README cards from the Material palette in material-theme/.

Edit PROJECTS, then run: python3 scripts/build_cards.py
"""
import pathlib
import re
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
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


def palette(name):
    src = (ROOT / "material-theme/lib_color_schemes.g.dart").read_text(encoding="utf-8")
    body = src.split(f"const {name} = ColorScheme(")[1].split(");\n")[0]
    return {k: f"#{v}" for k, v in re.findall(r"(\w+) : Color\(0xFF(\w{6})\)", body)}


def project(name, lines, zh, stack, c):
    chips, x = "", 24
    for tag in stack:
        w = round(len(tag) * 6.9 + 22)
        chips += (
            f'<rect x="{x}" y="134" width="{w}" height="26" rx="8" fill="{c["primaryContainer"]}"/>'
            f'<text x="{x + w / 2}" y="151.5" font-size="12.5" text-anchor="middle" fill="{c["onPrimaryContainer"]}">{escape(tag)}</text>'
        )
        x += w + 8
    desc = "".join(
        f'<text x="24" y="{68 + i * 20}" font-size="14.5" fill="{c["onSecondaryContainer"]}">{escape(s)}</text>'
        for i, s in enumerate(lines)
    )
    desc += f'<text x="24" y="112" font-size="12.5" fill="{c["onSurfaceVariant"]}">{escape(zh)}</text>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 182" role="img" aria-label="{name}">'
        f'<rect width="420" height="182" rx="16" fill="{c["secondaryContainer"]}"/><g font-family="{FONT}">'
        f'<text x="24" y="40" font-size="19" font-weight="600" fill="{c["primary"]}">{name}</text>{desc}{chips}</g></svg>\n'
    )


def eplab(c):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 150" role="img" aria-label="Elegant Practice Laboratory, eplab.top">'
        f'<rect width="1200" height="150" rx="28" fill="{c["secondaryContainer"]}"/><g font-family="{FONT}">'
        f'<text x="72" y="58" font-size="34" font-weight="700" fill="{c["onSecondaryContainer"]}">Elegant Practice Laboratory</text>'
        f'<text x="72" y="92" font-size="21" fill="{c["onSecondaryContainer"]}">Flutter best practices, code conventions and open source</text>'
        f'<text x="72" y="122" font-size="18" fill="{c["onSurfaceVariant"]}">优雅实践实验室 · Flutter 最佳实践、代码规范与开源共建</text>'
        f'<rect x="902" y="41" width="226" height="68" rx="34" fill="{c["primary"]}"/>'
        f'<text x="1015" y="84" font-size="26" font-weight="600" text-anchor="middle" fill="{c["onPrimary"]}">eplab.top →</text></g></svg>\n'
    )


def wave(levels, start, opacity):
    """One wave layer; levels are (left, dip, middle, right) heights, looped."""
    d = [f"M0 0V{a}Q300 {b} 600 {m}T1200 {r}V0Z" for a, b, m, r in (*levels, levels[0])]
    return (
        f'<path d="{d[0]}" fill="url(#g)" opacity="{opacity}"><animate attributeName="d" dur="20s" begin="{start}s" '
        f'repeatCount="indefinite" values="{";".join(d)}"/></path>'
    )


def banner(left, right, fg):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 290" role="img" aria-label="lilua: a developer, but make it Flutter">'
        f'<defs><linearGradient id="g"><stop stop-color="{left}"/><stop offset="1" stop-color="{right}"/></linearGradient></defs>'
        + wave(((215, 270, 230, 265), (250, 270, 240, 225), (280, 235, 280, 225)), 0, 0.55)
        + wave(((235, 290, 255, 270), (255, 210, 210, 240), (248, 218, 255, 278)), -10, 0.75)
        + f'<g font-family="{FONT}" text-anchor="middle" fill="{fg}"><text x="600" y="112" font-size="92" font-weight="700">lilua</text>'
        '<text x="600" y="158" font-size="30" font-weight="500">A developer, but make it Flutter</text>'
        '<text x="600" y="192" font-size="21">码农，但是 Flutter</text></g></svg>\n'
    )


for mode, scheme in (("light", "lightColorScheme"), ("dark", "darkColorScheme")):
    colors = palette(scheme)
    ends = ("inversePrimary", "primaryContainer") if mode == "light" else ("onPrimary", "primaryContainer")
    art = banner(*(colors[k] for k in ends), colors["onPrimaryContainer"])
    (OUT / f"banner-{mode}.svg").write_text(art, encoding="utf-8")
    (OUT / f"eplab-{mode}.svg").write_text(eplab(colors), encoding="utf-8")
    for repo, (text, zh, tags) in PROJECTS.items():
        (OUT / f"{repo}-{mode}.svg").write_text(project(repo, text, zh, tags, colors), encoding="utf-8")
