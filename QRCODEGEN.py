import qrcode
from pathlib import Path

# ---------------- INPUTS ----------------

file_name = "kykamerch.png"
link = "https://kykamerch.com/"

# ----------------------------------------

output = Path(__file__).resolve().parent / file_name

qr = qrcode.make(link.strip())
qr.save(output)

print(f"QR code saved to: {output}")