---
name: cloud-blender
description: >-
  Install Blender headless in this cloud container on demand and build, light and render 3D scenes with Python (bpy).
  Use for Blender, 3D scenes, turntables, rendering .glb models (e.g. from free-ai-media TRELLIS), ブレンダー, 3DCG.
---
# Blender in the cloud (headless, CPU)
Install only when needed (about 400 MB, 1-2 min); skip if ~/tools/blender/blender exists:
```bash
mkdir -p ~/tools && cd ~/tools && B=https://download.blender.org/release/Blender5.3
curl -sSL -o b.tar.xz $B/blender-5.3.0-linux-x64.tar.xz && curl -sSL $B/blender-5.3.0.sha256 | grep linux-x64 > b.sha
[ "$(cut -d' ' -f1 b.sha)" = "$(sha256sum b.tar.xz | cut -d' ' -f1)" ] && tar xf b.tar.xz && mv blender-5.3.0-linux-x64 blender
rm -f b.tar.xz b.sha; ~/tools/blender/blender -b --version | head -1
```
Newer release: list https://download.blender.org/release/ and verify its .sha256 the same way.
Run: `~/tools/blender/blender -b --python scene.py -- ARGS` (ARGS after "--" in sys.argv). Start with
`bpy.ops.wm.read_factory_settings(use_empty=True)`; import with `bpy.ops.import_scene.gltf`; normalise scale/floor via world bound boxes.
Measured here (4 CPU cores, no GPU): Cycles CPU + denoise; EEVEE needs a GPU, do not rely on it.
540x960: 48 samples about 20 s/frame, 16 samples about 8 s/frame. Tell the user the estimate before long renders; draft at low samples.
Blender 5.x has no FFMPEG output: render PNG frames (filepath "out_####"), then
`ffmpeg -framerate 24 -i out_%04d.png -c:v libx264 -crf 17 -pix_fmt yuv420p out.mp4`.
Area lights near 450 W key / 120 W fill keep textured TRELLIS models from washing out.
Look at a tile strip of frames before delivering; hand over .glb/.blend files for the user's own Blender.
