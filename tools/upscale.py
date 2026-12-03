"""AI-upscale a video on CPU with a Real-ESRGAN model (via spandrel), then resize to a target width.

usage: python3 upscale.py in.mp4 out.mp4 [target_width=1080] [model=~/tools/models/realesr-general-x4v3.pth]
Frames are piped through ffmpeg; audio is copied from the input when present.
"""
import os, subprocess, sys, time, json
import numpy as np, torch
from spandrel import ModelLoader

src, dst = sys.argv[1], sys.argv[2]
target_w = int(sys.argv[3]) if len(sys.argv) > 3 else 1080
model_path = os.path.expanduser(sys.argv[4] if len(sys.argv) > 4 else "~/tools/models/realesr-general-x4v3.pth")

info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
    "stream=width,height,r_frame_rate", "-of", "json", src]))["streams"][0]
w, h, fps = info["width"], info["height"], info["r_frame_rate"]

torch.set_num_threads(os.cpu_count())
dev = 'cuda' if torch.cuda.is_available() else 'cpu'   # a GPU (e.g. Kaggle T4) is about 20x faster
model = ModelLoader().load_from_file(model_path).eval().to(dev)
if dev == 'cuda': model = model.half()
scale = model.scale
out_w = target_w
out_h = round(h * target_w / w / 2) * 2

reader = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                          stdout=subprocess.PIPE)
writer = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{w*scale}x{h*scale}", "-r", fps, "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?",
    "-vf", f"scale={out_w}:{out_h}:flags=lanczos", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
    "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)

n, t0 = 0, time.time()
with torch.inference_mode():
    while True:
        buf = reader.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        x = torch.from_numpy(np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()).permute(2, 0, 1)[None].to(dev)
        x = (x.half() if dev == 'cuda' else x.float()) / 255
        y = model(x).float().clamp(0, 1)[0].permute(1, 2, 0).mul(255).round().byte().cpu().numpy()
        writer.stdin.write(y.tobytes())
        n += 1
writer.stdin.close(); writer.wait(); reader.wait()
print(f"{n} frames x{scale} -> {out_w}x{out_h} in {time.time()-t0:.0f}s ({(time.time()-t0)/max(n,1):.1f}s/frame)")
