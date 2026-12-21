# ================================================
# IMPORTS
# ================================================
import qrcode
from pathlib import Path

# ================================================
# VARIABLES
# ================================================
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

data = input("Enter text or URL: ").strip()

# ================================================
# QR CODE CREATING
# ================================================
if not data:
    print("Error: Text or URL cannot be empty!")
    exit()

qr = qrcode.make(data)
output_file = output_dir / "qr.png"
qr.save(output_file)

print(f"QR code successfully generated: {output_file}")
