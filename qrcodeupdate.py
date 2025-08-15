import qrcode
from PIL import Image

qr=qrcode.QRCode(version=1,
                 error_correction=qrcode.constants.ERROR_CORRECT_H,
                 box_size=10,border=2,)

qr.add_data("https://th.bing.com/th/id/OIP.VwUIxemJi5aTGBAatvD57AHaE4?w=289&h=191&c=7&r=0&o=7&dpr=1.1&pid=1.7&rm=3")
qr.make(fit=True)
img=qr.make_image(fill_color="white",back_color="red")
img.save("photo.png")
