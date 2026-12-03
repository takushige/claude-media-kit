"""Run a Python script on a free Kaggle GPU and download what it writes.

usage: python3 kaggle_run.py job.py OUT_DIR [--slug name] [--input file ...] [--no-gpu] [--timeout 3600]

- The Kaggle key is injected by the network proxy (header Authorization) for www.kaggle.com: never put it in code.
- The script runs in /kaggle/working; every file it writes there comes back into OUT_DIR.
- --input files (images, audio, small clips) are embedded in the job (base64) and written next to the script first;
  keep them small (a few MB in total).
- Free GPU quota is about 30 h a week on a verified (phone) account; jobs are private.
"""
import argparse, base64, json, os, sys, time, urllib.request, urllib.parse

API = "https://www.kaggle.com/api/v1"


def call(path, body=None):
    req = urllib.request.Request(API + path, method="POST" if body is not None else "GET",
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read() or b"{}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job"); ap.add_argument("out")
    ap.add_argument("--slug"); ap.add_argument("--input", nargs="*", default=[])
    ap.add_argument("--no-gpu", action="store_true"); ap.add_argument("--machine", default=None, help="NvidiaTeslaT4 (default) or NvidiaTeslaP100"); ap.add_argument("--timeout", type=int, default=3600)
    a = ap.parse_args()
    code = open(a.job, encoding="utf-8").read()
    pre = ["import base64 as _b64"]
    for f in a.input:
        pre.append(f"open({os.path.basename(f)!r}, 'wb').write(_b64.b64decode({base64.b64encode(open(f, 'rb').read()).decode()!r}))")
    text = "\n".join(pre) + "\n" + code
    slug = a.slug or os.path.splitext(os.path.basename(a.job))[0].replace("_", "-").lower()
    r = call("/kernels/push", {"newTitle": slug, "text": text, "language": "python", "kernelType": "script",
                               "isPrivate": True, "enableGpu": not a.no_gpu, "enableInternet": True,
                               "datasetDataSources": [], "competitionDataSources": [], "kernelDataSources": [], "categoryIds": [],
                               **({"machineShape": a.machine} if a.machine else {})})
    if r.get("error"): sys.exit(f"push failed: {r['error']}")
    user, kslug = r["ref"].strip("/").split("/")[1:3]
    print(f"pushed {r['url']} (version {r.get('versionNumber')})", flush=True)
    q = urllib.parse.urlencode({"userName": user, "kernelSlug": kslug})
    t0, last = time.time(), None
    while True:
        st = call(f"/kernels/status?{q}")
        s = str(st.get("status", "")).lower()
        if s != last: print(f"{time.time() - t0:5.0f}s {s}", flush=True); last = s
        if "complete" in s or "error" in s or "cancel" in s: break
        if time.time() - t0 > a.timeout: sys.exit("timed out waiting for Kaggle")
        time.sleep(15)
    out = call(f"/kernels/output?{q}")
    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, "kaggle_log.txt"), "w").write(out.get("log") or "")
    for f in out.get("files", []):
        name = os.path.basename(f.get("fileName") or f.get("name") or "file")
        urllib.request.urlretrieve(f["url"], os.path.join(a.out, name)); print("got", name)
    if "complete" not in s:
        sys.exit(f"job ended with status {s}; see {a.out}/kaggle_log.txt ({st.get('failureMessage') or ''})")


if __name__ == "__main__":
    main()
