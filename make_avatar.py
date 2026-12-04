"""
Unga GitHub profile photo-va pixel-art aaga maathi assets/about.svg ulla vechidum.

Use:
  pip install pillow
  python make_avatar.py              -> GitHub la irunthu auto download pannum (the-abrar)
  python make_avatar.py me.jpg       -> unga PC la irukkura photo use pannum
  python make_avatar.py me.jpg --color   -> grayscale illama colour pixel photo
Repo folder (README.md irukkura idam) la run pannunga.
"""
import sys, io, urllib.request
from PIL import Image

USER   = "the-abrar"
NAME   = "Mohammed Abrar"
TAGLINE= "TypeScript developer. Working on jaz-store right now."
META   = "1 followers · 10 repositories · ★ 9 stars"
GRID   = 16          # pixel count (16 = detailed, 12 = chunkier)
args   = [a for a in sys.argv[1:] if not a.startswith("--")]
COLOR  = "--color" in sys.argv

if args:
    img = Image.open(args[0])
else:
    req = urllib.request.Request(f"https://github.com/{USER}.png?size=300", headers={"User-Agent": "Mozilla/5.0"})
    img = Image.open(io.BytesIO(urllib.request.urlopen(req).read()))

img = img.convert("RGB")
w, h = img.size; s = min(w, h)
img = img.crop(((w-s)//2, (h-s)//2, (w-s)//2+s, (h-s)//2+s)).resize((GRID, GRID), Image.BILINEAR)
if not COLOR: img = img.convert("L").convert("RGB")

F = "font-family=\"'Courier New',Courier,monospace\""
cell = 120 / GRID
rects = ""
for y in range(GRID):
    for x in range(GRID):
        r, g, b = img.getpixel((x, y))
        rects += f'<rect x="{640+x*cell:.2f}" y="{44+y*cell:.2f}" width="{cell+0.4:.2f}" height="{cell+0.4:.2f}" fill="rgb({r},{g},{b})"/>'

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 210" width="800" height="210">
<rect x="1" y="1" width="798" height="208" rx="14" fill="#131a24" stroke="#222c3a" stroke-width="2"/>
<text x="32" y="44" {F} font-size="16" fill="#3fdc5e" letter-spacing="2">&gt; ABOUT</text>
{rects}
<rect x="636" y="40" width="128" height="128" fill="none" stroke="#fff" stroke-width="4"/>
<text x="32" y="112" {F} font-size="34" font-weight="bold" fill="#fff">{NAME}</text>
<text x="32" y="148" {F} font-size="16" fill="#aab3c2">{TAGLINE}</text>
<text x="32" y="190" {F} font-size="12" fill="#6b7686" letter-spacing="1">{META}</text>
</svg>'''
open("assets/about.svg", "w", encoding="utf-8").write(svg)
print("Done! assets/about.svg update aaiduchu. Commit + push pannunga.")
