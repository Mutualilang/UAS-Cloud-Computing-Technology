import cv2
from pathlib import Path

TRAIN = {"IMG_4665","IMG_4668","IMG_4670","IMG_4671","IMG_4672","IMG_4673","IMG_4675","IMG_4676","IMG_4678","IMG_4679","IMG_4681","IMG_4682"}
VAL = {"IMG_4667","IMG_4674","IMG_4677"}
TEST = {"IMG_4669","IMG_4680"}

for f in sorted(Path(r"D:\Club").glob("*")):
    c = cv2.VideoCapture(str(f))
    if not c.isOpened():
        continue
    sec = c.get(cv2.CAP_PROP_FRAME_COUNT) / (c.get(cv2.CAP_PROP_FPS) or 30)
    tag = "TRAIN" if f.stem in TRAIN else "VAL" if f.stem in VAL else "TEST" if f.stem in TEST else "UNUSED"
    print(f"{f.name:20} {sec:6.1f}s  {tag}")