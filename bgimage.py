import qrcode
from PIL import Image


qr = qrcode.QRCode(
    version=4,  # Increased version to allow more space for the image
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
    box_size=10,
    border=2,
)


qr.add_data("https://th.bing.com/th/id/OIP.VwUIxemJi5aTGBAatvD57AHaE4?w=289&h=191")
qr.make(fit=True)


qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')


logo = Image.open("Screenshot (272).png")

qr_width, qr_height = qr_img.size
logo_size = qr_width // 4  # Logo size will be 1/4th of QR code width

logo = logo.resize((logo_size, logo_size))


pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
qr_img.paste(logo, pos)


qr_img.save("qr_with_logo.png")
