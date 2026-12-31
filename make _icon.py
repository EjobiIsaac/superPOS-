from PIL import Image, ImageDraw

def create_icon(path="icon.ico"):
    size = 256
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Rounded dark slate square + emerald inner accent
    d.rounded_rectangle([12, 12, 244, 244], radius=48, fill="#0f172a", outline="#16a34a", width=10)
    d.rounded_rectangle([32, 32, 224, 92], radius=20, fill="#16a34a")
    # Crisp white POS barcode lines at top
    for x, w in [(52, 8), (68, 4), (80, 10), (98, 4), (110, 8), (126, 6), (140, 10), (158, 4), (170, 8), (186, 6), (198, 4)]:
        d.rectangle([x, 44, x + w, 80], fill="#ffffff")
    # Bold white shopping cart basket + wheels
    d.line([(54, 114), (78, 114), (96, 178), (188, 178), (204, 128), (84, 128)], fill="#ffffff", width=12, joint="curve")
    d.ellipse([96, 190, 122, 216], fill="#22c55e")
    d.ellipse([166, 190, 192, 216], fill="#22c55e")
    img.save(path, format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])

if __name__ == "__main__":
    create_icon()
