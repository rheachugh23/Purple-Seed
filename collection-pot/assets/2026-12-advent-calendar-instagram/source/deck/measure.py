"""Adds measured line counts to deck_content.json (Faro for titles, Inter for body)."""
import json
from PIL import ImageFont
FARO = "/home/user/Purple-Seed/collection-pot/brand/fonts/Faro-DisplayLucky.otf"
INTER = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
INTER_I = "/usr/share/fonts/opentype/inter/Inter-Italic.otf"
fonts = {}
def lines(text, path, pt, width_in, slack=1.04):
    key = (path, pt)
    if key not in fonts: fonts[key] = ImageFont.truetype(path, pt * 10)  # 10x for precision
    f = fonts[key]; maxw = width_in * 72 * 10 / slack
    n, cur = 1, ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if f.getlength(trial) > maxw and cur:
            n += 1; cur = word
        else:
            cur = trial
    return n
d = json.load(open("deck_content.json"))
W = 7.83
for p in d["posts"]:
    p["L"] = {
        "title": lines(p["title"], FARO, 36, W),
        "idea": lines(p["idea"], INTER, 16, W),
        "items": [lines(t, INTER, 14, W - 0.35) for t in p["items"]],
        "vo": lines(p["vo"], INTER_I, 14, W) if p.get("vo") else 0,
        "meta": [lines(b, INTER, 13, (W - 0.6) / 3) for _, b in p["meta"]],
    }
json.dump(d, open("deck_content.json", "w"), ensure_ascii=False, indent=1)
print({p["sid"]: p["L"]["title"] for p in d["posts"]})
