import json, shutil
from pathlib import Path
from collections import defaultdict

ROOT = Path("datasets/m0-1aa6e695")
OUT = Path("datasets/m0_split")

# PHASE 2: fill these in after you see the summary, e.g. ["IMG_4669", "IMG_4676"]
TEST_VIDEOS = ["IMG_4669", "IMG_4680"]
VAL_VIDEOS = ["IMG_4667", "IMG_4674", "IMG_4677"]

# hash (from the image url) -> video name + original filename
info = {}
with open("m0.ndjson", encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        if d.get("type") != "image":
            continue
        h = d["url"].split("/")[-1].split(".")[0]
        video = d["file"].split("_frame_")[0]
        info[h] = (video, d["file"])

rows = []
for split in ["train", "val"]:
    for img in (ROOT / "images" / split).glob("*"):
        h = img.stem.rsplit("_", 1)[0]
        video, orig = info[h]
        lbl = ROOT / "labels" / split / (img.stem + ".txt")
        rows.append((video, orig, img, lbl))

# summary per video
stats = defaultdict(lambda: [0, 0, 0])  # images, male, female
for video, orig, img, lbl in rows:
    stats[video][0] += 1
    if lbl.exists():
        for ln in lbl.read_text().strip().splitlines():
            if ln.split()[0] == "0":
                stats[video][1] += 1
            else:
                stats[video][2] += 1
print("video, images, male boxes, female boxes")
for v in sorted(stats):
    print(v, *stats[v])

if not TEST_VIDEOS:
    print("\nPhase 1 done. Pick test/val videos, fill the lists, run again.")
    raise SystemExit

# build the new dataset
for video, orig, img, lbl in rows:
    split = "test" if video in TEST_VIDEOS else "val" if video in VAL_VIDEOS else "train"
    stem = Path(orig).stem
    (OUT / "images" / split).mkdir(parents=True, exist_ok=True)
    (OUT / "labels" / split).mkdir(parents=True, exist_ok=True)
    shutil.copy(img, OUT / "images" / split / (stem + img.suffix))
    dst = OUT / "labels" / split / (stem + ".txt")
    dst.write_text(lbl.read_text() if lbl.exists() else "")

(OUT / "data.yaml").write_text(
    f"path: {OUT.resolve().as_posix()}\n"
    "train: images/train\nval: images/val\ntest: images/test\n"
    "names:\n  0: Male\n  1: Female\n"
)
print("Built", OUT)