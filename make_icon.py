from PIL import Image

im = Image.open("icon.png").convert("RGBA")
w, h = im.size
s = max(w, h)
canvas = Image.new("RGBA", (s, s), (0, 0, 0, 0))
canvas.paste(im, ((s - w) // 2, (s - h) // 2), im)
canvas.resize((256, 256), Image.LANCZOS).save(
    "icon.ico",
    format="ICO",
    sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)],
)
print("icon.ico created")
