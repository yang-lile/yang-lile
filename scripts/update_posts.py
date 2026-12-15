"""把 eplab.top 的最新文章写进 README，跳过带「单词英雄」标签的文章。

RSS 只包含最新 15 篇，所以会和 README 里已有的文章合并，
避免技术文章被游戏更新日志挤出 RSS 后从列表里消失。
"""
import html
import pathlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED = "https://eplab.top/rss/"
SKIP_TAGS = {"单词英雄"}
COUNT = 5
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
BLOCK = re.compile(r"(<!-- POSTS:START -->\n).*?(<!-- POSTS:END -->)", re.S)
LINE = re.compile(r'<li><a href="(.*?)">(.*?)</a> <sub>(\d{4}-\d\d-\d\d)</sub></li>')


def from_feed():
    req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (readme-posts)"})
    with urllib.request.urlopen(req, timeout=30) as res:
        items = ET.fromstring(res.read()).findall("./channel/item")
    if not items:
        sys.exit("RSS 里没有文章，README 保持不变")
    posts, skipped = {}, set()
    for item in items:
        link = item.findtext("link").strip()
        if SKIP_TAGS & {(c.text or "").strip() for c in item.findall("category")}:
            skipped.add(link)
            continue
        date = parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()
        posts[link] = (date, item.findtext("title").strip())
    return posts, skipped


def main():
    text = README.read_text(encoding="utf-8")
    block = BLOCK.search(text)
    if not block:
        sys.exit("README 里找不到 POSTS 标记")
    posts = {html.unescape(u): (d, html.unescape(t)) for u, t, d in LINE.findall(block[0])}
    fresh, skipped = from_feed()
    posts.update(fresh)
    latest = sorted(((d, t, u) for u, (d, t) in posts.items() if u not in skipped), reverse=True)[:COUNT]
    rows = "".join(
        f'  <li><a href="{html.escape(u)}">{html.escape(t)}</a> <sub>{d}</sub></li>\n' for d, t, u in latest
    )
    new = BLOCK.sub(lambda m: f"{m[1]}<ul>\n{rows}</ul>\n{m[2]}", text)
    if new != text:
        README.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
