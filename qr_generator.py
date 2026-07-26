import qrcode


def generate_qr(data):
    qr = qrcode.QRCode(
        version=1,
        box_size=12,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    return qr.make_image(
        fill_color="black",
        back_color="white"
    )