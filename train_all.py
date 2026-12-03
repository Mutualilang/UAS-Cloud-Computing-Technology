from pathlib import Path
from ultralytics import YOLO

DATA = str(Path("datasets/m0_split/data.yaml").resolve())

# one change per experiment, everything else stays at baseline
EXPERIMENTS = [
    ("m1_seed0",      "yolo26s.pt", dict(seed=0)),
    ("m1_seed1",      "yolo26s.pt", dict(seed=1)),
    ("r1_imgsz960",   "yolo26s.pt", dict(seed=0, imgsz=960)),   # config change
    ("r2_brightness", "yolo26s.pt", dict(seed=0, hsv_v=0.6)),   # config change
    ("r3_model_m",    "yolo26m.pt", dict(seed=0)),              # config change
]


def main():
    log = Path("experiments.csv")
    if not log.exists():
        log.write_text("name,weights,changes,precision,recall,mAP50,mAP50-95\n")
    for name, weights, changes in EXPERIMENTS:
        if Path(f"runs/detect/{name}/weights/best.pt").exists():
            print("skip", name)
            continue
        args = dict(imgsz=640, epochs=100, patience=30, batch=8,
                    device=0, workers=4, name=name, exist_ok=True)
        args.update(changes)
        YOLO(weights).train(data=DATA, **args)
        best = YOLO(f"runs/detect/{name}/weights/best.pt")
        r = best.val(data=DATA, split="val", imgsz=args["imgsz"], name=name + "_val")
        with log.open("a") as f:
            f.write(f"{name},{weights},{changes},{r.box.mp:.3f},{r.box.mr:.3f},"
                    f"{r.box.map50:.3f},{r.box.map:.3f}\n".replace(", ", ";"))


if __name__ == "__main__":
    main()