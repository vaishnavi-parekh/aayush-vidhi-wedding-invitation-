from pathlib import Path
import base64
from PIL import Image

p = Path(r"D:\Do not delete\Downloads\Invitation-Editor\Aayush-Vidhi-Editable-Invitation\Aayush-Vidhi-Invitation-Updated.html")
c = p.read_text(encoding="utf-8")
out = Path(r"D:\Do not delete\Downloads\Invitation-Editor\Aayush-Vidhi-Editable-Invitation\assets")

i = c.find("ganpati:`data:image/webp;base64,")
start = c.find("base64,", i) + 7
end = c.find("`", start)
(out / "ganpati.webp").write_bytes(base64.b64decode(c[start:end]))
print("ganpati bytes", end - start)

keys = ["wedding", "vivahKhel", "mehendi", "engagement", "haldi"]
for k in keys:
    token = k + ":`data:image/webp;base64,"
    i = c.find(token)
    start = c.find("base64,", i) + 7
    end = c.find("`", start)
    dest = out / f"caricature-{k}.webp"
    dest.write_bytes(base64.b64decode(c[start:end]))
    im = Image.open(dest)
    print(k, im.size, im.mode)

hands = Image.open(out / "countdown-hands.webp")
print("hands", hands.size, hands.mode)
if hands.mode == "RGBA":
    print("alpha", hands.getchannel("A").getextrema())

eng = Image.open(r"C:\Users\Vaishnavi\.cursor\projects\d-Do-not-delete-Downloads-Invitation-Editor\assets\engagment-456c9412-080e-4b7f-b064-d4997a22f31b.jpg")
print("engage", eng.size, eng.mode)
