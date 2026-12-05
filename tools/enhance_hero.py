"""Adds the REDLINE 3.0 animated overlay to YOUR existing hero artwork without touching the artwork itself.
Usage:  python3 tools/enhance_hero.py path/to/redline-hero.svg
A backup is saved next to it as redline-hero.backup.svg."""
import sys, shutil, os
p = sys.argv[1] if len(sys.argv) > 1 else "redline-hero.svg"
frag = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hero", "hero-overlay.svgfrag"), encoding="utf-8").read()
svg = open(p, encoding="utf-8").read()
if "rlH3-" in svg: sys.exit("Overlay already applied.")
i = svg.rfind("</svg>")
if i < 0: sys.exit("No closing </svg> found; is this an SVG file?")
shutil.copy(p, p.replace(".svg", ".backup.svg"))
open(p, "w", encoding="utf-8").write(svg[:i] + frag + "\n" + svg[i:])
print("Overlay added. Backup saved.")
