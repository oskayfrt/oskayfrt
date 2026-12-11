from pathlib import Path
from urllib.request import urlopen, Request
import re
from xml.etree import ElementTree as ET

colors = {
    "#0d1117": "#101719", "#0e1116": "#101719", "#0d1116": "#101719",
    "#30363d": "#394b30", "#0366d6": "#b5ff40", "#58a6ff": "#b5ff40",
    "#8b949e": "#a4b2ac", "#c9d1d9": "#d2ddd5", "#3fb950": "#b5ff40",
    "#2ea043": "#b5ff40", "#39d353": "#b5ff40", "#b07219": "#b5ff40",
    "#3572a5": "#7ebc32", "#f1e05a": "#ffad42", "#3178c6": "#4d9e72",
    "#da5b0b": "#e77e42", "#ffffff": "#f4f7f4",
}
for name in ("profile-details", "stats", "repos-per-language"):
    url = f"https://github-profile-summary-cards.vercel.app/api/cards/{name}?username=oskayfrt&theme=github_dark"
    with urlopen(Request(url, headers={"User-Agent": "oskayfrt-profile"}), timeout=30) as response:
        svg = response.read(1000000).decode("utf-8")
    root = ET.fromstring(svg)
    if not root.tag.endswith("svg") or len(svg) < 1000:
        raise ValueError(f"Invalid SVG: {name}")
    svg = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: colors.get(m.group().lower(), m.group()), svg)
    Path(f"dist/{name}-obsidian.svg").write_text(svg, encoding="utf-8")
