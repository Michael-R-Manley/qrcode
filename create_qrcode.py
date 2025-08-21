'''-------------------------------------------------------------
| Michael Manley (mike.manley@gmail.com)
| Create a QR with Logo
-------------------------------------------------------------'''
import os
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image

def CreateQR(p_data:str, p_logo_dir:str = ""):
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=ERROR_CORRECT_H,
            box_size=10,
            border=4
        )

        qr.add_data(p_data)
        qr.make(fit=True)

        qr_img = qr.make_image(fill_color="black", back_color="white")
        qr_width, qr_height = qr_img.size

        logo_size = int(qr_width * 0.25)
        if p_logo_dir: 
            logo = Image.open(p_logo_dir)
            logo = logo.resize((logo_size, logo_size))

        pos =((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
        if p_logo_dir:qr_img.paste(logo, pos)

        file_name = os.path.join(os.getcwd(), "qrcode.png")
        qr_img.save(file_name)
        print(f"Saved {file_name}!")
    except Exception as e:
        return str(e)

CreateQR(r"https://github.com/Michael-R-Manley/", r"C:\Users\mikem\Downloads\github_logo_icon_229278.png")