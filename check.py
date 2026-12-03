from pathlib import Path

path = Path("datasets/m0_split")
for split in ["train", "val", "test"]:
    img_dir = path / "images" / split
    lbl_dir = path / "labels" / split
    imgs = list(img_dir.glob("*")) if img_dir.exists() else []
    txts = list(lbl_dir.glob("*.txt")) if lbl_dir.exists() else []
    boxes = sum(len(t.read_text().strip().splitlines()) for t in txts)
    print(split, "images:", len(imgs), "label files:", len(txts), "boxes:", boxes)