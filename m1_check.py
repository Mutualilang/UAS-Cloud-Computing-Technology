from ultralytics import YOLO

def main():
    m = YOLO("runs/detect/m1_seed0/weights/best.pt")
    r = m.val(data="datasets/m0_split/data.yaml", split="val", conf=0.25,
              plots=True, name="m1_seed0_val_conf25")
    for i, n in enumerate(["Male", "Female"]):
        print(n, "P=%.3f R=%.3f mAP50=%.3f mAP50-95=%.3f" % (r.box.p[i], r.box.r[i], r.box.ap50[i], r.box.ap[i]))

if __name__ == "__main__":
    main()