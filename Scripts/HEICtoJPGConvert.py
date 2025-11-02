from pathlib import Path
from PIL import Image
import pillow_heif
import piexif
import shutil

INPUT = Path("./Output")
OUTPUT = Path("./Converted")
OUTPUT.mkdir(exist_ok=True)


def convert_heic_to_jpg_with_exif(src, dst):
    # Read HEIC file
    heif_file = pillow_heif.read_heif(src)

    # ✅ NEW METHOD — EXIF is stored in heif_file.info["exif"]
    exif_bytes = heif_file.info.get("exif")

    # Load EXIF data if available
    if exif_bytes:
        exif_dict = piexif.load(exif_bytes)
        exif_out = piexif.dump(exif_dict)
    else:
        exif_out = None

    # Convert HEIC → PIL Image
    image = Image.frombytes(
        heif_file.mode,
        heif_file.size,
        heif_file.data,
        "raw"
    )

    # Save as JPEG with EXIF preserved
    if exif_out:
        image.save(dst, "JPEG", quality=95, exif=exif_out)
    else:
        image.save(dst, "JPEG", quality=95)


def process_all():
    for f in INPUT.iterdir():
        if not f.is_file():
            continue

        ext = f.suffix.lower()

        # ✅ Convert HEIC/HEIF → JPG
        if ext in [".heic", ".heif"]:
            out = OUTPUT / (f.stem + ".jpg")
            print(f"Converting HEIC with metadata: {f.name}")
            convert_heic_to_jpg_with_exif(str(f), str(out))

        else:
            # ✅ Copy everything else unchanged
            print(f"Copying: {f.name}")
            shutil.copy2(f, OUTPUT / f.name)


if __name__ == "__main__":
    process_all()
