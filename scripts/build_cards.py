"""Draw the README cards from the Material palette in material-theme/.

Edit PROJECTS, then run: python3 scripts/build_cards.py
"""
import pathlib
import re
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONT = "system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"

# name: (two description lines, tech stack)
PROJECTS = {
    "flutter_lua_bridge": (
        ("Typed, synchronous Dart ↔ Lua bridge for Flutter,", "with Lua compiled from source."),
        ("Dart", "Lua / Teal", "C", "FFI", "build_runner"),
    ),
    "lua_studio": (
        ("Write, run and package Lua apps as APKs", "right on an Android phone. Beta."),
        ("Flutter", "Dart", "Lua", "Kotlin"),
    ),
    "memes_manager": (
        ("Collect, organize and share memes", "on mobile, web and Windows."),
        ("Flutter", "Riverpod", "Hooks", "Freezed"),
    ),
    "flutter_assistant": (
        ("A hands-on gallery for learning", "Flutter widgets and packages."),
        ("Flutter", "Dart", "Material"),
    ),
    "see_it_later": (
        ("Minimal self-hosted read-it-later service:", "one Go binary and one SQLite file."),
        ("Go", "SQLite", "JavaScript", "Docker"),
    ),
    "riverpod": (
        ("Simplified Chinese translation", "of the Riverpod documentation."),
        ("Flutter", "Dart", "Docs", "i18n"),
    ),
}


def palette(name):
    src = (ROOT / "material-theme/lib_color_schemes.g.dart").read_text(encoding="utf-8")
    body = src.split(f"const {name} = ColorScheme(")[1].split(");\n")[0]
    return {k: f"#{v}" for k, v in re.findall(r"(\w+) : Color\(0xFF(\w{6})\)", body)}


def project(name, lines, stack, c):
    chips, x = "", 24
    for tag in stack:
        w = round(len(tag) * 6.9 + 22)
        chips += (
            f'<rect x="{x}" y="112" width="{w}" height="26" rx="8" fill="{c["primaryContainer"]}"/>'
            f'<text x="{x + w / 2}" y="129.5" font-size="12.5" text-anchor="middle" fill="{c["onPrimaryContainer"]}">{escape(tag)}</text>'
        )
        x += w + 8
    desc = "".join(
        f'<text x="24" y="{68 + i * 20}" font-size="14.5" fill="{c["onSecondaryContainer"]}">{escape(s)}</text>'
        for i, s in enumerate(lines)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 160" role="img" aria-label="{name}">'
        f'<rect width="420" height="160" rx="16" fill="{c["secondaryContainer"]}"/><g font-family="{FONT}">'
        f'<text x="24" y="40" font-size="19" font-weight="600" fill="{c["primary"]}">{name}</text>{desc}{chips}</g></svg>\n'
    )


def eplab(c):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 150" role="img" aria-label="Elegant Practice Laboratory, eplab.top">'
        f'<rect width="1200" height="150" rx="28" fill="{c["secondaryContainer"]}"/><g font-family="{FONT}">'
        f'<text x="72" y="70" font-size="34" font-weight="700" fill="{c["onSecondaryContainer"]}">Elegant Practice Laboratory</text>'
        f'<text x="72" y="110" font-size="22" fill="{c["onSecondaryContainer"]}">Flutter best practices, code conventions and open source</text>'
        f'<rect x="902" y="41" width="226" height="68" rx="34" fill="{c["primary"]}"/>'
        f'<text x="1015" y="84" font-size="26" font-weight="600" text-anchor="middle" fill="{c["onPrimary"]}">eplab.top →</text></g></svg>\n'
    )


for mode, scheme in (("light", "lightColorScheme"), ("dark", "darkColorScheme")):
    colors = palette(scheme)
    (OUT / f"eplab-{mode}.svg").write_text(eplab(colors), encoding="utf-8")
    for repo, (text, tags) in PROJECTS.items():
        (OUT / f"{repo}-{mode}.svg").write_text(project(repo, text, tags, colors), encoding="utf-8")
