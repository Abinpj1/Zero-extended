import glob, os, re, shutil, struct, subprocess, zlib

subprocess.run(["git", "clone", "--depth", "1", "https://github.com/aman-nitb-cse/Aurex-Browser.git", "/tmp/upstream"], check=True)

for target in ["app/src/main/java", "app/src/main/kotlin", "app/src/main/res", "app/src/main/AndroidManifest.xml", "app/build.gradle.kts"]:
    if os.path.isdir(target):
        shutil.rmtree(target)
    elif os.path.exists(target):
        os.remove(target)

for folder in ["java", "kotlin", "res"]:
    src = f"/tmp/upstream/app/src/main/{folder}"
    if os.path.exists(src):
        shutil.copytree(src, f"app/src/main/{folder}")

shutil.copy("/tmp/upstream/app/src/main/AndroidManifest.xml", "app/src/main/AndroidManifest.xml")
shutil.copy("/tmp/upstream/app/build.gradle.kts", "app/build.gradle.kts")

with open("app/build.gradle.kts", "r") as f:
    g = f.read()
g = re.sub(r'applicationId = "[^"]*"', 'applicationId = "com.abinpj1.zeroextended"', g)
g = g.replace("aurex debug", "Zero Extended").replace("Aurex Browser", "Zero Extended")
with open("app/build.gradle.kts", "w") as f:
    f.write(g)

with open("app/src/main/AndroidManifest.xml", "r") as f:
    m = f.read()
m = re.sub(r'android:label="[^"]*"', 'android:label="Zero Extended"', m, count=1)
with open("app/src/main/AndroidManifest.xml", "w") as f:
    f.write(m)

def clean_text(s):
    s = s.replace("aman-nitb-cse/Aurex-Browser", "Abinpj1/Zero-extended").replace("aman-nitb-cse", "Abinpj1")
    s = re.sub(r'"(AMAN|Aman|aman)"', '"Abin"', s)
    s = s.replace("Aurex Browser", "Zero Extended").replace("Aurex Player", "Zero Player")
    s = s.replace("Aurex is up to date", "Zero Extended is up to date").replace("Aurex is up-to-date", "Zero Extended is up-to-date")
    s = s.replace(">Aurex<", ">Zero Extended<").replace('"Aurex"', '"Zero Extended"')
    s = re.sub(r'Aurex · Built by [^"<]+', 'Zero · Built by Abin', s)
    s = s.replace("aurex_oss", "zero_browser_ex")
    return s

for p in glob.glob("app/src/main/res/values*/*.xml"):
    with open(p, "r") as f:
        txt = f.read()
    with open(p, "w") as f:
        f.write(clean_text(txt))

for p in glob.glob("app/src/main/**/*.kt", recursive=True):
    with open(p, "r") as f:
        txt = f.read()
    with open(p, "w") as f:
        f.write(clean_text(txt))

bg = '<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><path android:fillColor="#000000" android:pathData="M0,0h108v108h-108z"/></vector>'
fg = '<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><path android:fillColor="#FFFFFF" android:pathData="M34,32 H74 V40 L45,68 H74 V76 H34 V68 L63,40 H34 Z"/></vector>'
full = '<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><path android:fillColor="#000000" android:pathData="M0,0h108v108h-108z"/><path android:fillColor="#FFFFFF" android:pathData="M34,32 H74 V40 L45,68 H74 V76 H34 V68 L63,40 H34 Z"/></vector>'

def make_z_png(sz=192):
    raw = bytearray()
    for y in range(sz):
        raw.append(0)
        ny = y / sz
        for x in range(sz):
            nx = x / sz
            in_z = (0.28 <= nx <= 0.72 and 0.28 <= ny <= 0.36) or (0.28 <= nx <= 0.72 and 0.64 <= ny <= 0.72) or (0.28 <= nx <= 0.72 and 0.36 <= ny <= 0.64 and abs((nx + ny) - 1.0) <= 0.065)
            raw.extend(b"\xff\xff\xff\xff" if in_z else b"\x00\x00\x00\xff")
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", sz, sz, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b"")

os.makedirs("app/src/main/res/drawable", exist_ok=True)
with open("app/src/main/res/drawable/ic_launcher_background.xml", "w") as f:
    f.write(bg)
with open("app/src/main/res/drawable/ic_launcher_foreground.xml", "w") as f:
    f.write(fg)

for p in glob.glob("app/src/main/res/mipmap*/ic_launcher*.png") + glob.glob("app/src/main/res/mipmap*/ic_launcher*.webp"):
    with open(os.path.splitext(p)[0] + ".png", "wb") as f:
        f.write(make_z_png())
    if p.endswith(".webp"):
        os.remove(p)

for p in glob.glob("app/src/main/res/drawable*/*"):
    fn = os.path.basename(p).lower()
    if any(k in fn for k in ["logo", "aurex", "about", "player", "launcher", "brand", "app_icon"]):
        if fn.endswith(".xml"):
            with open(p, "w") as f:
                f.write(full)
        elif fn.endswith((".png", ".webp")):
            with open(os.path.splitext(p)[0] + ".png", "wb") as f:
                f.write(make_z_png())
            if fn.endswith(".webp"):
                os.remove(p)
                
