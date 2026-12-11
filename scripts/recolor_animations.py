from pathlib import Path
import re
colors = {"#0d1117":"#080b0e","#161b22":"#1a2420","#0e4429":"#294121","#006d32":"#4d7628","#26a641":"#7ebc32","#39d353":"#b5ff40","#8b949e":"#a4b2ac","#ffffff":"#b5ff40"}
for path in Path("dist").glob("pacman-contribution-graph*.svg"):
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: colors.get(m.group().lower(), m.group()), svg)
    path.write_text(svg, encoding="utf-8")
