"""Replace Capacitor's default launcher icons with the app icon."""
import os, shutil, sys
from PIL import Image
res = sys.argv[1]
src = Image.open(sys.argv[2]).convert("RGBA")
sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
for d, n in sizes.items():
    folder = os.path.join(res, f"mipmap-{d}")
    os.makedirs(folder, exist_ok=True)
    im = src.resize((n, n), Image.LANCZOS)
    for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
        im.save(os.path.join(folder, name))
shutil.rmtree(os.path.join(res, "mipmap-anydpi-v26"), ignore_errors=True)
