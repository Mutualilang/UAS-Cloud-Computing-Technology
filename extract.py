import cv2
from pathlib import Path

VIDEOS = ["IMG_4665", "IMG_4668", "IMG_4670", "IMG_4671", "IMG_4672", "IMG_4673",
          "IMG_4675", "IMG_4676", "IMG_4678", "IMG_4679", "IMG_4681", "IMG_4682"]
SRC = Path(r"D:\Club")
OUT = Path("new_frames")
EVERY_SEC = 3
MAX_PER_VIDEO = 20

OUT.mkdir(exist_ok=True)
for v in VIDEOS:
    files = list(SRC.glob(v + ".*"))
    if not files:
        print("not found:", v)
        continue
    cap = cv2.VideoCapture(str(files[0]))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    step = int(fps * EVERY_SEC)
    i = saved = 0
    while saved < MAX_PER_VIDEO:
        ok, frame = cap.read()
        if not ok:
            break
        if i % step == 0:
            saved += 1
            cv2.imwrite(str(OUT / f"{v}_new_{saved:03d}.jpg"), frame)
        i += 1
    cap.release()
    print(v, "saved", saved)