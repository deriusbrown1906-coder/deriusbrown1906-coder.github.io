#!/usr/bin/env python3
"""Builds the DPB favicon for each page in that page's theme colors.

Edit the colors below, run `python3 favicons/build.py`, commit the changed favicon.svg files.
Each entry: bg = tile color, text = "DPB" color, tail = "rownai" color (it fades off the edge),
stripe = bar along the bottom. Entries with a folder in this repo are written there; the Georgia
dashboard lives in its own repo, so pass its path as the first argument to write it too.
"""
import sys, pathlib
THEMES = {
  ".":                          dict(bg="#23272e", text="#ffffff", tail="#BA0C2F", stripe="#BA0C2F"),  # home
  "commercial-readiness-tracker": dict(bg="#0b5d3b", text="#ffffff", tail="#dcfae6", stripe="#b54708"),
  "SLA-Response-Desk":          dict(bg="#0e7c86", text="#ffffff", tail="#e1f3f4", stripe="#16202e"),
  "georgia-dashboard":          dict(bg="#BA0C2F", text="#ffffff", tail="#e07a8c", stripe="#23272e"),  # other repo
}
def svg(bg, text, tail, stripe):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'>"
      f"<defs><linearGradient id='f' x1='0' x2='1'><stop offset='.72' stop-color='{bg}' stop-opacity='0'/><stop offset='1' stop-color='{bg}'/></linearGradient></defs>"
      f"<rect width='64' height='64' rx='14' fill='{bg}'/>"
      f"<text x='3' y='39' font-family='Arial,Helvetica,sans-serif' font-weight='800' font-size='21' fill='{text}'>DPB<tspan fill='{tail}' font-weight='600'>rownai</tspan></text>"
      f"<rect width='64' height='64' rx='14' fill='url(#f)'/><rect y='50' width='64' height='6' fill='{stripe}'/></svg>\n")
root = pathlib.Path(__file__).resolve().parent.parent
geo = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
for folder, c in THEMES.items():
    out = (geo if folder == "georgia-dashboard" else root / folder) if folder != "georgia-dashboard" or geo else None
    if out is None: continue
    (out / "favicon.svg").write_text(svg(**c)); print("wrote", out / "favicon.svg")
