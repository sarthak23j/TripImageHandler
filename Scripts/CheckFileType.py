from PIL import Image

imgs = [
    "./Renamed/2025-10-26-Goa-004.jpg",
    "./Converted/2025-10-26-Goa-004.jpg",
    "./Input/IMG_3255.jpg"
]

def detect_real_filetype(path):
    with open(path, "rb") as f:
        header = f.read(64)

    # ------------------------------
    # JPEG (magic bytes)
    # ------------------------------
    if header[:3] == b'\xff\xd8\xff':
        return "JPEG"

    # ------------------------------
    # HEIC / HEIF (ftyp box)
    # ------------------------------
    if b"ftyp" in header[:16]:  # ftyp must appear early
        if any(x in header for x in [b"heic", b"heix", b"hevc", b"mif1"]):
            return "HEIC"

    # ------------------------------
    # MP4 / MOV (ISO Base Media)
    # ------------------------------
    if b"ftyp" in header[:16]:
        # Common MP4 identifiers
        if any(x in header for x in [b"isom", b"iso2", b"mp41", b"mp42"]):
            return "MP4"

        # Apple QuickTime / MOV identifiers
        if any(x in header for x in [b"qt  ", b"moov"]):
            return "MOV"

    # ------------------------------
    # DAT or Unknown
    # ------------------------------
    return "UNKNOWN"

for img in imgs:
    print(detect_real_filetype(img))
    
Image.open(imgs[1])