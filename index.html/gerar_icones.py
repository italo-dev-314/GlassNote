from PIL import Image, ImageDraw, ImageFont

def create_icon(size, filename):
    img = Image.new("RGBA", (size, size), (4, 10, 24, 255))
    draw = ImageDraw.Draw(img)

    # Borda arredondada azul neon
    pad = int(size * 0.05)
    radius = int(size * 0.22)
    border_width = max(4, int(size * 0.035))

    draw.rounded_rectangle(
        [pad, pad, size - pad, size - pad],
        radius=radius,
        fill=(7, 20, 43, 255),
        outline=(59, 130, 246, 255),
        width=border_width,
    )

    # Monograma "GN" centralizado
    font_size = int(size * 0.42)
    try:
        font = ImageFont.truetype("arialbd.ttf", font_size)
    except OSError:
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", font_size)
        except OSError:
            font = ImageFont.load_default()

    text = "GN"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = (size - tw) / 2 - bbox[0]
    y = (size - th) / 2 - bbox[1]

    draw.text((x, y), text, fill=(96, 165, 250, 255), font=font)
    img.save(filename, "PNG")
    print(f"Gerado: {filename} ({size}x{size})")

create_icon(192, "icon-192.png")
create_icon(512, "icon-512.png")