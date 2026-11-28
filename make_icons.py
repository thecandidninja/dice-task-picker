from PIL import Image, ImageDraw

def pips(face):
    return {
        1: [(.5, .5)],
        2: [(.28, .28), (.72, .72)],
        3: [(.28, .28), (.5, .5), (.72, .72)],
        4: [(.28, .28), (.72, .28), (.28, .72), (.72, .72)],
        5: [(.28, .28), (.72, .28), (.5, .5), (.28, .72), (.72, .72)],
        6: [(.28, .28), (.72, .28), (.28, .5), (.72, .5), (.28, .72), (.72, .72)],
    }[face]

def make(size, name, die_frac, rounded_bg):
    S = size * 4
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    bg = (180, 83, 42, 255)
    if rounded_bg:
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=bg)
    else:
        d.rectangle([0, 0, S, S], fill=bg)
    die = int(S * die_frac)
    x0 = (S - die) // 2
    y0 = (S - die) // 2
    d.rounded_rectangle([x0 + int(S*0.01), y0 + int(S*0.025), x0 + die + int(S*0.01), y0 + die + int(S*0.025)],
                        radius=int(die * 0.2), fill=(110, 48, 22, 255))
    d.rounded_rectangle([x0, y0, x0 + die, y0 + die], radius=int(die * 0.2), fill=(255, 250, 240, 255))
    r = int(die * 0.075)
    for px, py in pips(5):
        cx = x0 + int(die * px)
        cy = y0 + int(die * py)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(60, 30, 15, 255))
    img = img.resize((size, size), Image.LANCZOS)
    img.save(name)

make(192, "icon-192.png", 0.62, True)
make(512, "icon-512.png", 0.62, True)
make(512, "icon-maskable-512.png", 0.46, False)
