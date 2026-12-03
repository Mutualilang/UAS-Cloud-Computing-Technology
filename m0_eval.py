from pathlib import Path
import shutil
from ultralytics import YOLO
import ultralytics


def main():
    print("ultralytics version:", ultralytics.__version__)  # write this in your report

    SRC = Path("datasets/m0_split")
    OUT = Path("datasets/m0_person")

    # 1) copy val/test with every label turned into class 0 (person)
    for split in ["val", "test"]:
        for target in [split, "both"]:
            (OUT / "images" / target).mkdir(parents=True, exist_ok=True)
            (OUT / "labels" / target).mkdir(parents=True, exist_ok=True)
        for img in (SRC / "images" / split).glob("*"):
            lbl = SRC / "labels" / split / (img.stem + ".txt")
            lines = lbl.read_text().strip().splitlines() if lbl.exists() else []
            new = "\n".join("0 " + " ".join(l.split()[1:]) for l in lines)
            for target in [split, "both"]:
                shutil.copy(img, OUT / "images" / target / img.name)
                (OUT / "labels" / target / (img.stem + ".txt")).write_text(new)

    # 2) one yaml per evaluation set
    for name, folder in [("m0_test", "test"), ("m0_evidence", "both")]:
        p = (OUT / "images" / folder).resolve().as_posix()
        (OUT / f"{name}.yaml").write_text(f"train: {p}\nval: {p}\nnames:\n  0: person\n")

    # 3) evaluate M0 (pretrained, no training)
    m0 = YOLO("yolo26s.pt")
    for name in ["m0_test", "m0_evidence"]:
        r = m0.val(data=str(OUT / f"{name}.yaml"), imgsz=640, classes=[0], plots=True, name=name)
        print(f"\n{name}: P={r.box.mp:.3f}  R={r.box.mr:.3f}  mAP50={r.box.map50:.3f}  mAP50-95={r.box.map:.3f}\n")

    # 4) save M0's predictions as pictures, for your 10 failure examples
    m0.predict(source=str(OUT / "images" / "both"), classes=[0], conf=0.25, save=True, name="m0_preds")


if __name__ == "__main__":
    main()