from pathlib import Path
import re
colors = {"#0d1117":"#091322","#161b22":"#122337","#0e4429":"#19444d","#006d32":"#237b7d","#26a641":"#36b5ac","#39d353":"#65e8d9","#8b949e":"#adc0d4","#ffffff":"#65e8d9"}
for path in Path("dist").glob("pacman-contribution-graph*.svg"):
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: colors.get(m.group().lower(), m.group()), svg)
    path.write_text(svg, encoding="utf-8")
