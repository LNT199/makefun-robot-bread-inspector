"""Entry image: a flour-dusted kitchen robot proudly presenting a
hilariously lopsided sourdough loaf at its inspection counter,
complete with a straight ruler and a green-check clipboard.
"""

from pathlib import Path

MAX_ASSET_BYTES = 1024 * 1024  # 1 MiB sanity limit


def main():
    here = Path(__file__).resolve().parent
    asset = here / "robot-bread.jpg"
    data = asset.read_bytes()
    if len(data) >= MAX_ASSET_BYTES:
        raise ValueError(f"Asset is {len(data)} bytes, expected under 1 MiB")

    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.png"
        out_path.write_bytes(data)
    except OSError:
        out_dir = Path("./output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.png"
        out_path.write_bytes(data)

    print(f"Wrote {len(data)} bytes to {out_path}")


if __name__ == "__main__":
    main()
