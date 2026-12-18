from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (247, 243, 236)
INK = (25, 27, 31)
MUTED = (107, 112, 120)
ACCENT = (217, 72, 47)
LINE = (226, 220, 210)

B = "/workspace/work/fonts/NotoSansKR-Bold.ttf"
R = "/workspace/work/fonts/NotoSansKR-Regular.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# top accent bar
d.rectangle([0, 0, W, 8], fill=ACCENT)

# soft circle on right (like original)
circle = Image.new("RGBA", (W, H), (0, 0, 0, 0))
cd = ImageDraw.Draw(circle)
cd.ellipse([700, -180, 1480, 600], fill=(238, 231, 219, 255))
img = Image.alpha_composite(img.convert("RGBA"), circle).convert("RGB")
d = ImageDraw.Draw(img)

def f(path, size):
    return ImageFont.truetype(path, size)

# kicker
d.text((68, 84), "SUSHI MALA JARO MAP", font=f(B, 20), fill=ACCENT)
# title
d.text((64, 128), "스시마라자로 맵", font=f(B, 86), fill=INK)
# subtitle
d.text((68, 268), "일본 · 중국 마운자로 원정 총정리", font=f(B, 38), fill=INK)
# desc
d.text((68, 320), "가격 · 공항 동선 · 세관 한도 · 실전 회화까지 한 페이지에", font=f(R, 24), fill=MUTED)

# cards
cards = [
    ("JP", (14, 122, 85), "일본 31곳", "도쿄 · 오사카 · 교토 · 후쿠오카 · 나고야", "삿포로 · 오키나와 · 4본 7,980엔부터", 42),
    ("CN", ACCENT, "중국 56곳 + 유심 3", "상하이 · 항저우 · 닝보 등 10개 도시", "병원 34 · 약국 22 · 차이나모바일 3", 33),
    ("KR", (87, 93, 103), "세관 12개·3개월", "1펜만 넘어도 전량 통관 보류", "2026-11-12 시행 기준", 33),
]
x = 68
cw, ch = 336, 176
for tag, color, big, s1, s2, bsz in cards:
    d.rounded_rectangle([x, 372, x + cw, 372 + ch], radius=14, fill=(255, 255, 255), outline=LINE, width=2)
    d.rounded_rectangle([x + 20, 392, x + 20 + 54, 392 + 30], radius=7, fill=color)
    tw = d.textlength(tag, font=f(B, 16))
    d.text((x + 20 + (54 - tw) / 2, 398), tag, font=f(B, 16), fill=(255, 255, 255))
    d.text((x + 20, 440), big, font=f(B, bsz), fill=INK)
    d.text((x + 20, 498), s1, font=f(R, 15), fill=MUTED)
    d.text((x + 20, 522), s2, font=f(R, 15), fill=MUTED)
    x += cw + 22

# footer
d.text((68, 574), "spaltino.github.io/sushimarajaro-map", font=f(R, 21), fill=MUTED)
lab = "갱신 2026-12-18"
d.text((W - 68 - d.textlength(lab, font=f(R, 21)), 574), lab, font=f(R, 21), fill=MUTED)

img.save("/workspace/work/c_sushimarajaro-map/og-image.png", optimize=True)
print("ok")
