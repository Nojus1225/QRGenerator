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

qr_data:str = str(input("Enter text or URL: ")).strip()
if not qr_data: print("Error: Text or URL cannot be empty!"), exit()

qr_file_name:str = str(input("Input QR code file name (extension .png): "))
if (output_dir / f"{qr_file_name}.png").exists(): print("Error: file with this name already exist!"), exit()

try:
    qr_box_size = int(input("Input QR Code box size (only numbers): "))
    qr_border_size = int(input("Input QR Code border size (only numbers): "))
except ValueError:
    print("Error: please input only numbers.")

if qr_box_size <= 0 or qr_border_size < 0:
    print("Error: Box size must be positive and border cannot be negative!")
    exit()

# ================================================
# QR CODE CREATING
# ================================================
qr = qrcode.QRCode(box_size=qr_box_size, border=qr_border_size)
qr.add_data(qr_data)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save(output_dir / f"{qr_file_name}.png")

print(f"QR code successfully generated: {output_dir}/{qr_file_name}.png")
