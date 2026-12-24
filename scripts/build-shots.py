#!/usr/bin/env python3
"""Rebuild every screenshot on the site from the source projects.

Captures that bake in a device bezel, or the macOS simulator's window chrome,
are cropped to the screen itself -- status bar and all -- so the CSS device
frame wraps a real screen instead of a picture of another phone. The crop
boxes below were measured off the sources; the comment on each says what it is.

Sizes are chosen by where the image is used:
  reel frames  440px  the device frame never shows more than ~172px CSS
  gallery      760px  also the lightbox source, so it must survive fullscreen
  index rows   390px  small thumbnails behind a collapsed <details>
"""
import os
from PIL import Image

X   = "/Users/dauka/Desktop/all folders/xcode"
JTS = "/Users/dauka/Desktop/JTS/just-to-study/AppStoreAssets/raw/iphone-6.9/en/light"
FAM = f"{X}/personal/Family/design/portfolio"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/img")

REEL = (440, 72)
GAL  = (760, 74)
ROW  = (390, 72)

# source, destination, (width, quality), crop box or None
# crop boxes are (x, y, w, h) of the screen inside the capture
JOBS = [
    # --- Just To Study AI: clean iPhone 6.9" captures, no crop needed
    (f"{JTS}/01_call.png",                "shots/jts/01.jpg", REEL, None),
    (f"{JTS}/03_home.png",                "shots/jts/02.jpg", REEL, None),
    (f"{JTS}/02_picker.png",              "shots/jts/03.jpg", REEL, None),
    (f"{JTS}/04c_practice_speaking.png",  "shots/jts/04.jpg", REEL, None),
    (f"{JTS}/05_ielts.png",               "shots/jts/05.jpg", REEL, None),
    (f"{JTS}/06_luna.png",                "shots/jts/06.jpg", REEL, None),

    # --- Friscora: raw iPhone 16 Pro screens
    (f"{X}/personal/Friscora/Friscora - Media/DashboardView.png", "shots/friscora/01.jpg", REEL, None),
    (f"{X}/personal/Friscora/Friscora - Media/AnalyticsView.png", "shots/friscora/02.jpg", REEL, None),
    (f"{X}/personal/Friscora/Friscora - Media/AddView.png",       "shots/friscora/03.jpg", REEL, None),
    (f"{X}/personal/Friscora/Friscora - Media/ScheduleView.png",  "shots/friscora/04.jpg", REEL, None),

    # --- Family: iPhone 17 Pro, captured from the app's own `-demoMain -demoLanguage en`
    #     screenshot mode. See design/portfolio/README.txt in the Family project for how,
    #     including the cache pre-seed its demo photos need.
    (f"{FAM}/shot-home.png",     "shots/family/01.jpg", REEL, None),
    (f"{FAM}/shot-feed.png",     "shots/family/02.jpg", REEL, None),
    (f"{FAM}/shot-wishlist.png", "shots/family/03.jpg", REEL, None),
    (f"{FAM}/shot-dates.png",    "shots/family/04.jpg", REEL, None),

    # --- AnotherLife: App Store creatives, shown as a gallery not in a frame
    *[(f"{X}/personal/AnotherLife/AnotherLife media/updated/{i}.png",
       f"shots/anotherlife/0{i}.jpg", GAL, None) for i in range(1, 7)],

    # --- Filmly: macOS simulator window captures, device drawn inside
    (f"{X}/personal/Filmly/Screenshots/FavoritesPage-3.png", "shots/filmly/01.jpg", ROW, (32, 170, 546, 1162)),
    (f"{X}/personal/Filmly/Screenshots/MovieCardPage-1.png", "shots/filmly/02.jpg", ROW, (32, 170, 546, 1162)),
    (f"{X}/personal/Filmly/Screenshots/FiltersPage.png",     "shots/filmly/03.jpg", ROW, (30, 167, 546, 1162)),

    # --- RecipeBook: simulator captures with a thin bezel
    (f"{X}/personal/RecipeBookApp/Screenshots/1.png", "shots/recipebook/01.jpg", ROW, (28, 22, 542, 1213)),
    (f"{X}/personal/RecipeBookApp/Screenshots/2.png", "shots/recipebook/02.jpg", ROW, (24, 26, 542, 1213)),
    (f"{X}/personal/RecipeBookApp/Screenshots/7.png", "shots/recipebook/03.jpg", ROW, (20, 23, 542, 1213)),

    # --- Clima: marketing mockups, an iPhone 12 drawn on a cream backdrop
    (f"{X}/udemy/Clima/Clima media/1.png", "shots/clima/01.jpg", ROW, (200, 25, 497, 1053)),
    (f"{X}/udemy/Clima/Clima media/3.png", "shots/clima/02.jpg", ROW, (197, 24, 497, 1053)),
    (f"{X}/udemy/Clima/Clima media/4.png", "shots/clima/03.jpg", ROW, (202, 26, 497, 1053)),

    # --- clean captures, no crop
    (f"{X}/cursor.ai/iPhone Weather Clone/WeatherApp media/1.png", "shots/weather/01.jpg", ROW, None),
    (f"{X}/cursor.ai/iPhone Weather Clone/WeatherApp media/2.png", "shots/weather/02.jpg", ROW, None),
    (f"{X}/cursor.ai/iPhone Weather Clone/WeatherApp media/3.png", "shots/weather/03.jpg", ROW, None),
    (f"{X}/udemy/Tipsy - IV/Tipsy media/tipsy-1.png", "shots/tipsy/01.jpg", ROW, None),
    (f"{X}/udemy/Tipsy - IV/Tipsy media/tipsy-2.png", "shots/tipsy/02.jpg", ROW, None),
    (f"{X}/udemy/Tipsy - IV/Tipsy media/tipsy-3.png", "shots/tipsy/03.jpg", ROW, None),
    (f"{X}/udemy/BMI-Calculator - II/BMI Calculator media/bmi-1.png", "shots/bmi/01.jpg", ROW, None),
    (f"{X}/udemy/BMI-Calculator - II/BMI Calculator media/bmi-2.png", "shots/bmi/02.jpg", ROW, None),
    (f"{X}/udemy/BMI-Calculator - II/BMI Calculator media/bmi-3.png", "shots/bmi/03.jpg", ROW, None),
    # Todoey: todoey-1 and -2 are a blank screen and a modal, so they are skipped
    (f"{X}/udemy/Todoey - V/Todoey media/todoey-5.png", "shots/todoey/01.jpg", ROW, None),
    (f"{X}/udemy/Todoey - V/Todoey media/todoey-3.png", "shots/todoey/02.jpg", ROW, None),
    (f"{X}/udemy/Todoey - V/Todoey media/todoey-4.png", "shots/todoey/03.jpg", ROW, None),
]

ICONS = [
    (f"{X}/personal/Family/Family/Assets.xcassets/AppIcon.appiconset/1024.png", "icons/family.png"),
]

def main():
    total = 0
    for src, rel, (width, quality), box in JOBS:
        assert os.path.exists(src), f"missing source: {src}"
        im = Image.open(src).convert("RGB")
        if box:
            x, y, w, h = box
            im = im.crop((x, y, x + w, y + h))
        w, h = im.size
        im = im.resize((width, round(h * width / w)), Image.LANCZOS)
        dst = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        im.save(dst, "JPEG", quality=quality, subsampling=0, optimize=True, progressive=True)
        size = os.path.getsize(dst); total += size
        print(f"{rel:28} {im.size[0]}x{im.size[1]}  ratio {im.size[0]/im.size[1]:.3f}  {size//1024}KB")
    for src, rel in ICONS:
        dst = os.path.join(OUT, rel)
        Image.open(src).convert("RGB").resize((192, 192), Image.LANCZOS).save(dst, "PNG", optimize=True)
        print(f"{rel:28} 192x192  {os.path.getsize(dst)//1024}KB")
    print(f"\nshots total: {total//1024}KB")

if __name__ == "__main__":
    main()
