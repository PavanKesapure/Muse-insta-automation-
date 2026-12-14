#!/usr/bin/env python3
"""Animate a static carousel cover PNG into a short looping MP4 (GIF-style).

Instagram carousels accept MP4 video slides mixed with images (same aspect/size,
each video needs a cover image). GIF files are NOT uploadable; this produces the
MP4 that goes in the carousel plus a preview GIF for chat viewing.

Animation (first frame = exact static cover, strong grid thumbnail):
- gentle breathing zoom 1.00 -> 1.055 -> 1.00 (sine, seamless loop)
- slight vertical parallax drift
- "SWIPE ->" starburst sticker slap-in (scale pop + settle) bottom-right
- sparkle pops around the sticker
Muted, 1080x1350, 30fps, H.264. Light: PIL frames + ffmpeg, seconds on CPU.

Usage: animate_cover.py --cover slide_01.png --out cover_animated.mp4 [--gif preview.gif] [--seconds 4]
"""
import argparse, math, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1350, 30
FONT_CANDIDATES = [
    os.path.expanduser("~/workspace/tools/assets/fonts/Anton-Regular.ttf"),
    os.path.expanduser("~/workspace/tools/assets/fonts/BebasNeue-Regular.ttf"),
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

def load_font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def starburst(draw, cx, cy, r, fill, outline, points=14, rot=0.0):
    pts = []
    for i in range(points * 2):
        ang = rot + i * math.pi / points
        rad = r if i % 2 == 0 else r * 0.78
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=fill, outline=outline, width=6)

def ease_out_back(x):
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def render_frames(cover_path, seconds):
    base = Image.open(cover_path).convert("RGB")
    if base.size != (W, H):
        base = base.resize((W, H), Image.LANCZOS)
    n = int(seconds * FPS)
    frames = []
    font = load_font(54)
    for i in range(n):
        t = i / n  # 0..1 loop phase
        zoom = 1.0 + 0.055 * (0.5 - 0.5 * math.cos(2 * math.pi * t))
        drift_y = int(10 * math.sin(2 * math.pi * t))
        cw, ch = int(W / zoom), int(H / zoom)
        x0 = (W - cw) // 2
        y0 = max(0, min(H - ch, (H - ch) // 2 + drift_y))
        frame = base.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
        # sticker slap-in at 0.5s, holds, gentle pulse; fades/scales out at loop end
        ts = i / FPS
        if ts >= 0.5:
            p = min(1.0, (ts - 0.5) / 0.35)
            scale = ease_out_back(p)
            if t > 0.92:
                scale *= max(0.0, 1 - (t - 0.92) / 0.08)
            if scale > 0.02:
                pulse = 1 + 0.04 * math.sin(2 * math.pi * (ts - 0.5) * 1.5)
                r = int(118 * scale * pulse)
                cx, cy = W - 175, H - 285
                layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(layer)
                starburst(d, cx, cy, r, (237, 189, 46, 255), (26, 23, 20, 255),
                          rot=math.radians(-12 + 4 * math.sin(2 * math.pi * t)))
                if r > 60:
                    d.text((cx, cy - 30), "SWIPE", font=font, anchor="mm", fill=(26, 23, 20, 255))
                    d.text((cx, cy + 32), "->", font=font, anchor="mm", fill=(200, 64, 42, 255))
                # sparkles
                for k, (sx, sy) in enumerate([(cx - 150, cy - 110), (cx + 40, cy - 165), (cx - 175, cy + 30)]):
                    sp = 0.5 + 0.5 * math.sin(2 * math.pi * (t * 2 + k / 3))
                    s = int(8 + 16 * sp * min(1.0, p))
                    d.polygon([(sx, sy - s), (sx + s // 3, sy - s // 3), (sx + s, sy),
                               (sx + s // 3, sy + s // 3), (sx, sy + s), (sx - s // 3, sy + s // 3),
                               (sx - s, sy), (sx - s // 3, sy - s // 3)], fill=(255, 253, 246, 255))
                frame = Image.alpha_composite(frame.convert("RGBA"), layer).convert("RGB")
        frames.append(frame)
    return frames

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cover", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--gif", default=None)
    ap.add_argument("--seconds", type=float, default=4.0)
    a = ap.parse_args()
    frames = render_frames(a.cover, a.seconds)
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo",
                             "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", str(FPS),
                             "-i", "-", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                             "-crf", "19", "-movflags", "+faststart", a.out],
                            stdin=subprocess.PIPE)
    for f in frames:
        proc.stdin.write(f.tobytes())
    proc.stdin.close(); proc.wait()
    if proc.returncode: raise SystemExit("ffmpeg failed")
    if a.gif:
        small = [f.resize((360, 450), Image.LANCZOS) for f in frames[::2]]
        small[0].save(a.gif, save_all=True, append_images=small[1:],
                      duration=int(2000 / FPS), loop=0, optimize=True)
    print(f"OK {a.out} frames={len(frames)} {W}x{H} {a.seconds}s")
    return 0

if __name__ == "__main__":
    sys.exit(main())
