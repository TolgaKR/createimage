import requests
import os
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime
import random

# === CONFIG ===
IMGBB_API_KEY = "a3147465ad9cda7e2a154d30d74c4550"
WEBHOOK_URL = "https://hooks.zapier.com/hooks/catch/25351837/u85p001/"
FONT_PATH = "C:/Windows/Fonts/arial.ttf"
QUOTES_FILE = "quotes_tr.txt"
OUTPUT_DIR = "output"

# === Ensure output folder ===
os.makedirs(OUTPUT_DIR, exist_ok=True)

# === Pick random quote ===
with open(QUOTES_FILE, "r", encoding="utf-8") as f:
    quote = random.choice(f.readlines()).strip()

# === Create image ===
background = Image.new("RGB", (1200, 675), (10, 20, 40))
draw = ImageDraw.Draw(background)
font = ImageFont.truetype(FONT_PATH, 36)
# Yeni Pillow sürümü için textbbox kullanalım
bbox = draw.textbbox((0, 0), quote, font=font)
w = bbox[2] - bbox[0]
h = bbox[3] - bbox[1]
draw.text(((1200 - w) / 2, (675 - h) / 2), quote, font=font, fill=(255, 255, 255))


filename = f"{datetime.now().strftime('%Y-%m-%d')}_quote.png"
image_path = os.path.join(OUTPUT_DIR, filename)
background.save(image_path)
print(f"Görsel oluşturuldu: {image_path}")

# === Upload to Imgbb ===
with open(image_path, "rb") as file:
    response = requests.post(
        "https://api.imgbb.com/1/upload",
        params={"key": IMGBB_API_KEY},
        files={"image": file}
    )
data = response.json()
img_url = data["data"]["url"]
print(f"Yüklendi -> {img_url}")

# === Send to Zapier Webhook ===
payload = {"image_url": img_url, "quote": quote}
r = requests.post(WEBHOOK_URL, json=payload)
print("Webhook tetiklendi:", r.status_code)
