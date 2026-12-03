---
name: free-ai-media
description: >-
  Make AI images, image-to-video clips, style transfers, motion transfer, image-to-3D models
  and Japanese narration for free (Hugging Face ZeroGPU Spaces + edge-tts), then finish with ffmpeg.
  Use for 無料で画像・動画・画風変換・3D・ナレーションを作る, or any AI media request without paid credits.
---
# Free AI media: Hugging Face ZeroGPU Spaces + edge-tts
The user's HF token is injected by the network proxy (header x-hf-authorization) for the hosts below.
Never pass hf_token or set the header yourself: `Client("https://<host>", verbose=False)` from gradio_client.
Free quota is a few GPU minutes a day: one call per shot, no trial loops. On a quota error stop and tell the user.
GPU jobs longer than 120 s need HF PRO (TRELLIS.2 asks 360 s, so use the older TRELLIS below).
Inputs: PNG/JPG through `handle_file(path)` (convert webp with ffmpeg). Outputs: temp paths (str, or dict with path/video): copy them out.
If a call fails on parameters, read `Client(url).view_api()`; check a Space is up at https://huggingface.co/api/spaces/OWNER/NAME (runtime.stage).
## Spaces
- Text to image: black-forest-labs-flux-1-dev.hf.space, api_name /infer
  prompt, seed, randomize_seed, width, height (<=1344), guidance_scale 3.5, num_inference_steps 24 -> (image, seed)
- Style edit: black-forest-labs-flux-1-kontext-dev.hf.space, /infer
  input_image, prompt ("Turn this into ...; keep the pose and composition"), seed, randomize_seed, guidance_scale 2.5, steps 28
- Image to video: zerogpu-aoti-wan2-2-fp8da-aoti-faster.hf.space, /generate_video
  input_image, prompt (motion + camera), steps 6, duration_seconds <=5, seed, randomize_seed -> (video, seed); 480p 16 fps
- Motion transfer (heavy): alexnasa-wan2-2-animate-zerogpu.hf.space, /animate_scene
  input_video, max_duration_s, edited_frame, rc_str, resolution_choice; read view_api first
- Image to 3D: trellis-community-trellis.hf.space: /start_session, then /preprocess_image(image), then
  /generate_and_extract_glb(image, multiimages=[], seed, ss_guidance_strength=7.5, ss_sampling_steps=12,
  slat_guidance_strength=3.0, slat_sampling_steps=12, multiimage_algo="stochastic") -> (preview video, glb, glb)
## Japanese narration (edge-tts, free)
edge-tts pins certifi, so point it at the proxy CA before importing it:
```python
import asyncio, os, certifi
certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import edge_tts
tts = edge_tts.Communicate(text, "ja-JP-NanamiNeural", proxy=os.environ.get("HTTPS_PROXY"))
asyncio.run(tts.save("narration.mp3"))
```
Voices: ja-JP-NanamiNeural (female), ja-JP-KeitaNeural (male).
## Finish and check (CPU, free)
Prefer ~/tools/upscale.py and ~/tools/interpolate.py over ffmpeg filters (much cleaner). First run `sh ~/tools/get-models.sh` (models + torch CPU, a few minutes, once per session):
- Frame interpolation first, at the source size: `python3 ~/tools/interpolate.py in.mp4 out.mp4 2` (RIFE 4.9 ONNX; 16 -> 32 fps, about 40 s for 5 s of 480p)
- Then AI upscale: `python3 ~/tools/upscale.py in.mp4 out.mp4 1080` (Real-ESRGAN general x4v3 via spandrel; about 5.5 s/frame on 4 cores, so 130 frames take about 12 min: run it in the background)
Fallback with ffmpeg only: `ffmpeg -i in.mp4 -vf "minterpolate=fps=30:mi_mode=mci,scale=1080:-2:flags=lanczos" -c:v libx264 -crf 17 -pix_fmt yuv420p out.mp4` (warps on fast motion).
Text overlays: the static ffmpeg 7 has no drawtext; use /usr/bin/ffmpeg for drawtext.
Free BGM: lemo-opuscar's core/audio/sampler.py plays CC0 instruments (vsco2ce, vcsl, karoryfer); write events (t, inst, pitch, dur, vel, pan), `S.render(ev, dur)`, then loudnorm to -14 LUFS. `S.credits(names)` writes the credit lines; piano and drum_kit are CC BY (credit required).
Before delivering, look at frames: `ffmpeg -i out.mp4 -vf "fps=2,scale=200:-1,tile=8x1" -frames:v 1 strip.jpg`.
## Kaggle (free GPU, about 30 h a week; key injected by the proxy for www.kaggle.com)
The kaggle CLI cannot be used here (it checks the token inside the request body); use the REST runner instead:
`python3 ~/tools/kaggle_run.py job.py OUT_DIR [--input img.png ...] [--no-gpu]` pushes job.py as a private script
(T4 GPU, internet on), waits, and downloads every file it wrote to /kaggle/working. Inputs are embedded (keep them small).
GPU jobs only start on a phone-verified account (verified; 2x T4 15 GB). Batch GPU jobs can wait in the queue from 10 min to over an hour,
max 2 GPU jobs at once (delete stuck ones: POST /api/v1/kernels.KernelsApiService/DeleteKernel {userName, kernelSlug}). If none ever starts, ask the user to check
Kaggle Settings > Phone verification. Account: takumattyorin.
## Workflows
- Character short: one FLUX reference sheet of the character -> every other shot made with Kontext FROM that reference
  (text-only FLUX drifts in design; Kontext keeps it) -> Wan per shot -> RIFE -> upscale -> concat + narration + captions + BGM.
- Photo in many styles: Kontext once per style -> Wan to animate the best ones.
- 3D asset: FLUX front view on a plain background -> TRELLIS glb -> Three.js or Blender.
- No AI model at all: lemo-opuscar skill (films in code). Paid upgrade: Kling MCP (needs credits).
Do not write prompts that imitate a named living artist or a specific studio.
