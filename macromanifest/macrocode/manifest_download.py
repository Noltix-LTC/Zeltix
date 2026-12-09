import json
import os
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# 1. Sample or Load Zeltix Manifest
MANIFEST_FILE = "zeltix.manifest.json"
if not os.path.exists(MANIFEST_FILE):
    sample_data = {
        "name": "zeltix-core-app",
        "version": "0.1.0",
        "entry_file": "main.zltx",
        "extension": ".zltx",
        "macros": {"DEBUG_MODE": "true", "MAX_NODES": "1024"},
        "dependencies": {"std_io": "1.2.0", "net_zltx": "0.9.4"},
        "build_flags": ["--optimize", "--strict-syntax"],
    }
    with open(MANIFEST_FILE, "w") as f:
        json.dump(sample_data, f, indent=2)

with open(MANIFEST_FILE, "r") as f:
    manifest = json.load(f)

# 2. Prepare Text Lines for Animation
lines = [
    f"=== ZELTIX MANIFEST RENDERER ===",
    f"Project   : {manifest.get('name')} (v{manifest.get('version')})",
    f"Entry     : {manifest.get('entry_file')} [{manifest.get('extension')}]",
    "",
    "[MACROS]",
    *[f"  -D {k} = {v}" for k, v in manifest.get("macros", {}).items()],
    "",
    "[DEPENDENCIES]",
    *[f"  * {k} @ {v}" for k, v in manifest.get("dependencies", {}).items()],
    "",
    "[BUILD FLAGS]",
    f"  {' '.join(manifest.get('build_flags', []))}",
    "",
    "[STATUS] Manifest validated & locked.",
]

# 3. Video Setup (Saves directly to your local Downloads folder)
downloads_dir = Path.home() / "Downloads"
downloads_dir.mkdir(parents=True, exist_ok=True)
output_path = str(downloads_dir / "zeltix_manifest.mp4")

WIDTH, HEIGHT = 1280, 720
FPS = 30
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
video = cv2.VideoWriter(output_path, fourcc, FPS, (WIDTH, HEIGHT))

try:
    font = ImageFont.truetype("DejaVuSansMono.ttf", 28)
except IOError:
    font = ImageFont.load_default()

# 4. Render Frames (Typewriter Reveal + Hold)
total_chars = sum(len(line) for line in lines)
reveal_frames = FPS * 4  # 4 seconds typing animation
hold_frames = FPS * 2    # 2 seconds pause at the end

for frame_idx in range(reveal_frames + hold_frames):
    img = Image.new("RGB", (WIDTH, HEIGHT), color=(18, 20, 28))
    draw = ImageDraw.Draw(img)

    # Header bar
    draw.rectangle([(0, 0), (WIDTH, 50)], fill=(32, 36, 50))
    draw.text((25, 12), "Zeltix Build Pipeline // Manifest Inspector", fill=(130, 170, 255), font=font)

    progress = min(1.0, frame_idx / max(1, reveal_frames))
    chars_to_show = int(total_chars * progress)

    y_offset = 85
    chars_drawn = 0

    for line in lines:
        if chars_drawn >= chars_to_show:
            break
        visible_text = line[: max(0, chars_to_show - chars_drawn)]
        chars_drawn += len(line)

        # Color coding
        color = (220, 225, 235)
        if line.startswith("==="):
            color = (100, 255, 180)
        elif line.startswith("["):
            color = (255, 200, 100)
        elif line.strip().startswith("-D"):
            color = (130, 220, 255)

        draw.text((50, y_offset), visible_text, fill=color, font=font)
        y_offset += 42

    frame_bgr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    video.write(frame_bgr)

video.release()
print(f"Video saved to: {output_path}")

# 5. Optional: Auto-trigger browser download if running in Google Colab
try:
    from google.colab import files
    files.download(output_path)
except ImportError:
    pass
