import os, numpy as np
from PIL import Image

X   = "/Users/dauka/Desktop/all folders/xcode"
JTS = "/Users/dauka/Desktop/JTS/just-to-study/AppStoreAssets/raw/iphone-6.9/en/light"
OUT = "/Users/dauka/Desktop/all folders/portfolio/assets/img"

def runs_of(idx):
    r, s, p = [], idx[0], idx[0]
    for v in idx[1:]:
        if v != p + 1: r.append((s, p)); s = v
        p = v
    r.append((s, p)); return r

def strip_chrome(a, y, ch):
    """Simulator window captures bake in a flat grey toolbar above the device."""
    h = a.shape[0]
    last = -1
    for ry in range(min(int(h * 0.25), y + ch)):
        row = a[ry]; med = np.median(row, axis=0)
        if 25 < med.mean() < 75 and (np.abs(row - med).sum(axis=1) < 18).mean() > 0.9:
            last = ry
    if last < 0: return y, ch
    ny = max(y, last + 1)
    return ny, ch - (ny - y)

def screen_crop(a, frac):
    h, w, _ = a.shape
    dark = np.where(a[int(h * frac)].sum(axis=1) // 3 < 70)[0]
    if len(dark) < 2: return None
    rs = [r for r in runs_of(dark) if r[1] - r[0] > 6]
    left  = [r for r in rs if r[1] < w / 2]
    right = [r for r in rs if r[0] > w / 2]
    if not left or not right: return None
    L, R = left[-1], right[0]
    bez = max(L[1] - L[0] + 1, R[1] - R[0] + 1)
    d = np.where(a[:, (L[0] + L[1]) // 2].sum(axis=1) // 3 < 70)[0]
    if len(d) < 2: return None
    top, bot = max(runs_of(d), key=lambda r: r[1] - r[0])
    y0, y1 = top + bez, bot - bez
    x0, x1 = L[1] + 1, R[0] - 1
    if x1 <= x0 or y1 <= y0: return None
    return (x0, y0, x1 - x0 + 1, y1 - y0 + 1)

def best_crop(a):
    cands = [c for c in (screen_crop(a, f) for f in (0.3, 0.5, 0.7, 0.4, 0.6)) if c]
    ok = [c for c in cands if 0.42 <= c[2] / c[3] <= 0.56]
    return ok[0] if ok else None

def make(src, rel, width, quality, crop=False):
    assert os.path.exists(src), src
    im = Image.open(src).convert("RGB")
    if crop:
        a = np.asarray(im).astype(int)
        c = best_crop(a)
        if not c:
            print(f"!! no crop {rel}"); return
        x, y, cw, ch = c
        y, ch = strip_chrome(a, y, ch)
        im = im.crop((x, y, x + cw, y + ch))
    w, h = im.size
    im = im.resize((width, round(h * width / w)), Image.LANCZOS)
    dst = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, "JPEG", quality=quality, subsampling=0, optimize=True, progressive=True)
    return im.size, os.path.getsize(dst)

REEL_W, REEL_Q = 440, 72      # device frame shows <=172px CSS
GAL_W,  GAL_Q  = 760, 74      # also the lightbox source
ROW_W,  ROW_Q  = 390, 72      # collapsed index rows

JOBS = [
 # --- JTS reel ---
 (f"{JTS}/01_call.png",  "shots/jts/01.jpg", REEL_W, REEL_Q, False),
 (f"{JTS}/03_home.png",  "shots/jts/02.jpg", REEL_W, REEL_Q, False),
 (f"{JTS}/02_picker.png","shots/jts/03.jpg", REEL_W, REEL_Q, False),
 (f"{JTS}/04c_practice_speaking.png", "shots/jts/04.jpg", REEL_W, REEL_Q, False),
 (f"{JTS}/05_ielts.png", "shots/jts/05.jpg", REEL_W, REEL_Q, False),
 (f"{JTS}/06_luna.png",  "shots/jts/06.jpg", REEL_W, REEL_Q, False),
 # --- Friscora reel (raw screens, not the marketing creatives) ---
 (f"{X}/personal/Friscora/Friscora - Media/DashboardView.png", "shots/friscora/01.jpg", REEL_W, REEL_Q, False),
 (f"{X}/personal/Friscora/Friscora - Media/AnalyticsView.png", "shots/friscora/02.jpg", REEL_W, REEL_Q, False),
 (f"{X}/personal/Friscora/Friscora - Media/AddView.png",       "shots/friscora/03.jpg", REEL_W, REEL_Q, False),
 (f"{X}/personal/Friscora/Friscora - Media/ScheduleView.png",  "shots/friscora/04.jpg", REEL_W, REEL_Q, False),
 # --- AnotherLife App Store creatives (gallery + lightbox) ---
 *[(f"{X}/personal/AnotherLife/AnotherLife media/updated/{i}.png",
    f"shots/anotherlife/0{i}.jpg", GAL_W, GAL_Q, False) for i in range(1, 7)],
 # --- index rows ---
 (f"{X}/personal/Filmly/Screenshots/FavoritesPage-3.png", "shots/filmly/01.jpg", ROW_W, ROW_Q, True),
 (f"{X}/personal/Filmly/Screenshots/MovieCardPage-1.png", "shots/filmly/02.jpg", ROW_W, ROW_Q, True),
 (f"{X}/personal/Filmly/Screenshots/FiltersPage.png",     "shots/filmly/03.jpg", ROW_W, ROW_Q, True),
 (f"{X}/personal/RecipeBookApp/Screenshots/1.png", "shots/recipebook/01.jpg", ROW_W, ROW_Q, True),
 (f"{X}/personal/RecipeBookApp/Screenshots/2.png", "shots/recipebook/02.jpg", ROW_W, ROW_Q, True),
 (f"{X}/personal/RecipeBookApp/Screenshots/7.png", "shots/recipebook/03.jpg", ROW_W, ROW_Q, True),
 (f"{X}/cursor.ai/iPhone Weather Clone/WeatherApp media/1.png", "shots/weather/01.jpg", ROW_W, ROW_Q, False),
 (f"{X}/cursor.ai/iPhone Weather Clone/WeatherApp media/2.png", "shots/weather/02.jpg", ROW_W, ROW_Q, False),
 (f"{X}/cursor.ai/iPhone Weather Clone/WeatherApp media/3.png", "shots/weather/03.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/Clima/Clima media/1.png", "shots/clima/01.jpg", ROW_W, ROW_Q, True),
 (f"{X}/udemy/Clima/Clima media/3.png", "shots/clima/02.jpg", ROW_W, ROW_Q, True),
 (f"{X}/udemy/Clima/Clima media/4.png", "shots/clima/03.jpg", ROW_W, ROW_Q, True),
 (f"{X}/udemy/Tipsy - IV/Tipsy media/tipsy-1.png", "shots/tipsy/01.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/Tipsy - IV/Tipsy media/tipsy-2.png", "shots/tipsy/02.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/Tipsy - IV/Tipsy media/tipsy-3.png", "shots/tipsy/03.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/BMI-Calculator - II/BMI Calculator media/bmi-1.png", "shots/bmi/01.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/BMI-Calculator - II/BMI Calculator media/bmi-2.png", "shots/bmi/02.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/BMI-Calculator - II/BMI Calculator media/bmi-3.png", "shots/bmi/03.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/Todoey - V/Todoey media/todoey-5.png", "shots/todoey/01.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/Todoey - V/Todoey media/todoey-3.png", "shots/todoey/02.jpg", ROW_W, ROW_Q, False),
 (f"{X}/udemy/Todoey - V/Todoey media/todoey-4.png", "shots/todoey/03.jpg", ROW_W, ROW_Q, False),
]

total = 0
dims = {}
for src, rel, w, q, crop in JOBS:
    r = make(src, rel, w, q, crop)
    if not r: continue
    (ow, oh), sz = r
    total += sz
    dims[rel] = (ow, oh)
    print(f"{rel:28} {ow}x{oh}  ratio {ow/oh:.3f}  {sz//1024}KB")
print(f"\nshots total: {total//1024}KB")
import json; json.dump(dims, open("dims.json","w"))
