import os
from PIL import Image

src = Image.open("app-icon.png").convert("RGBA")
sizes = {"mipmap-mdpi": 48, "mipmap-hdpi": 72, "mipmap-xhdpi": 96, "mipmap-xxhdpi": 144, "mipmap-xxxhdpi": 192}
fg_sizes = {"mipmap-mdpi": 108, "mipmap-hdpi": 162, "mipmap-xhdpi": 216, "mipmap-xxhdpi": 324, "mipmap-xxxhdpi": 432}
base = "android/app/src/main/res"

for folder, sz in sizes.items():
    d = os.path.join(base, folder)
    if os.path.isdir(d):
        im = src.resize((sz, sz), Image.Resampling.LANCZOS)
        im.save(os.path.join(d, "ic_launcher.png"))
        im.save(os.path.join(d, "ic_launcher_round.png"))
        fsz = fg_sizes[folder]
        canvas = Image.new("RGBA", (fsz, fsz), (10, 25, 34, 255))
        inner = int(fsz * 0.72)
        fg = src.resize((inner, inner), Image.Resampling.LANCZOS)
        off = (fsz - inner) // 2
        canvas.paste(fg, (off, off), fg)
        canvas.save(os.path.join(d, "ic_launcher_foreground.png"))

bg_xml = os.path.join(base, "values", "ic_launcher_background.xml")
if os.path.isfile(bg_xml):
    with open(bg_xml, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0A1922</color>\n</resources>\n')
print("Custom e-electricsmart icon applied.")
