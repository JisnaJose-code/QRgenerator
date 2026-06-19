import qrcode

text = input("Enter text or URL: ")

img = qrcode.make(text)

img.save("my_qr.png")

print("QR code saved as my_qr.png")