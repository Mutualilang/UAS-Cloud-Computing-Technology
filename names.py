from pathlib import Path

path = Path("datasets/m0-1aa6e695/images")
for split in ["train", "val"]:
    files = sorted(f.name for f in (path / split).glob("*"))
    print(split, len(files))
    for name in files[:15]:
        print("  ", name)