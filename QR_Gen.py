import qrcode
import os

# Create the folder if it doesn't exist
output_folder = "QR Codes"
os.makedirs(output_folder, exist_ok=True)

for i in range(1, 1001):
    unique_id = f"ID-{i:04d}"
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(unique_id)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(os.path.join(output_folder, f"qrcode_{unique_id}.png"))