"""AI frame interpolation on CPU with RIFE 4.9 (ONNX).

usage: python3 interpolate.py in.mp4 out.mp4 [factor=2]
Run it at the original resolution, before upscaling: it is much faster there.
"""
import json, os, subprocess, sys, time
import numpy as np, onnxruntime as ort

src, dst = sys.argv[1], sys.argv[2]
factor = int(sys.argv[3]) if len(sys.argv) > 3 else 2
info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
    "stream=width,height,r_frame_rate", "-of", "json", src]))["streams"][0]
w, h = info["width"], info["height"]
num, den = map(int, info["r_frame_rate"].split("/"))
ph, pw = (h + 63) // 64 * 64, (w + 63) // 64 * 64   # RIFE needs sizes divisible by 64

opts = ort.SessionOptions(); opts.intra_op_num_threads = os.cpu_count()
sess = ort.InferenceSession(os.path.expanduser("~/tools/models/rife49.onnx"), opts, providers=["CPUExecutionProvider"])

def to_tensor(buf):
    a = np.frombuffer(buf, np.uint8).reshape(h, w, 3).astype(np.float32) / 255
    a = np.pad(a, ((0, ph - h), (0, pw - w), (0, 0)), mode="edge")
    return a.transpose(2, 0, 1)[None]

def to_bytes(t):
    return (np.clip(t[0, :3, :h, :w].transpose(1, 2, 0), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes()

reader = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
writer = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
    "-r", f"{num*factor}/{den}", "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14",
    "-pix_fmt", "yuv420p", "-c:a", "copy", dst], stdin=subprocess.PIPE)

size, prev, n, t0 = w * h * 3, None, 0, time.time()
while True:
    buf = reader.stdout.read(size)
    if len(buf) < size:
        break
    cur = to_tensor(buf)
    if prev is not None:
        for k in range(1, factor):
            mid = sess.run(None, {"img0": prev, "img1": cur, "timestep": np.array([k / factor], np.float32)})[0]
            writer.stdin.write(to_bytes(mid)); n += 1
    writer.stdin.write(buf); n += 1
    prev = cur
# Repeat the last frame so the clip keeps its original length.
for _ in range(1, factor):
    writer.stdin.write(to_bytes(prev)); n += 1
writer.stdin.close(); writer.wait(); reader.wait()
print(f"{n} frames at {num*factor/den:g} fps in {time.time()-t0:.0f}s")
