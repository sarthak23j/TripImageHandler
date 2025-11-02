import os
import shutil
import datetime
from pathlib import Path

from PIL import Image
from PIL.ExifTags import TAGS
from pymediainfo import MediaInfo
import pillow_heif



def getDateTaken(path):
    path = str(path)
    ext = os.path.splitext(path)[1].lower()

    # ----------------------------------------------------
    # 1. PHOTOS (JPG, JPEG, PNG, HEIC)
    # ----------------------------------------------------
    if ext in [".jpg", ".jpeg", ".png", ".heic"]:
        try:
            # Load HEIC explicitly (iPhone photos)
            if ext == ".heic":
                heif_file = pillow_heif.read_heif(path)
                img = Image.frombytes(
                    heif_file.mode,
                    heif_file.size,
                    heif_file.data,
                    "raw",
                )
                exif = img.getexif()
            else:
                img = Image.open(path)
                exif = img._getexif()

            if exif:
                for tag_id, val in exif.items():
                    tag = TAGS.get(tag_id, tag_id)

                    if tag == "DateTimeOriginal":
                        dt = datetime.datetime.strptime(val, "%Y:%m:%d %H:%M:%S")
                        return dt.timestamp()
        except:
            pass

    # ----------------------------------------------------
    # 2. VIDEOS (MOV, MP4)
    # ----------------------------------------------------
    if ext in [".mov", ".mp4"]:
        try:
            media = MediaInfo.parse(path)
            for track in media.tracks:
                if track.track_type == "General":

                    if track.recorded_date:
                        txt = track.recorded_date.replace("UTC ", "")
                        dt = datetime.datetime.strptime(txt, "%Y-%m-%d %H:%M:%S")
                        return dt.timestamp()

                    if track.tagged_date:
                        txt = track.tagged_date.replace("UTC ", "")
                        dt = datetime.datetime.strptime(txt, "%Y-%m-%d %H:%M:%S")
                        return dt.timestamp()

                    if hasattr(track, "file_created_date") and track.file_created_date:
                        txt = track.file_created_date.replace("UTC ", "")
                        dt = datetime.datetime.strptime(txt, "%Y-%m-%d %H:%M:%S")
                        return dt.timestamp()

        except:
            pass

    # ----------------------------------------------------
    # 3. FALLBACK if no metadata
    # ----------------------------------------------------
    return os.path.getmtime(path)


def format_date(timestamp):
    dt = datetime.datetime.fromtimestamp(timestamp)
    return dt.strftime("%Y-%m-%d"), dt


def rename_by_creation(TripName, TripFolder, progress_callback=None):
    INPUT_DIR = Path(TripFolder)
    OUTPUT_DIR = Path("./Output")
    OUTPUT_DIR.mkdir(exist_ok=True)

    files = [f for f in INPUT_DIR.iterdir() if f.is_file()]

    # Collect timestamps
    items = []
    for f in files:
        ts = getDateTaken(f)
        items.append((f, ts))

    # Sort by timestamp
    items.sort(key=lambda x: x[1])

    current_date = None
    image_counter = 0
    video_counter = 0

    total_files = len(items)
    for i, (f, ts) in enumerate(items):
        date_str, dt = format_date(ts)

        # Reset numbering for each day
        if date_str != current_date:
            current_date = date_str
            image_counter = 1
            video_counter = 1

        is_video = f.suffix.lower() in [".mov", ".mp4"]

        if is_video:
            new_name = f"V-{date_str} - {TripName} - {video_counter:03d}{f.suffix}"
            video_counter += 1
        else:
            new_name = f"{date_str} - {TripName} - {image_counter:03d}{f.suffix}"
            image_counter += 1

        target_path = OUTPUT_DIR / new_name

        shutil.copy2(f, target_path)

        print(f"Copied: {f.name}  →  {new_name}")

        if progress_callback:
            progress = (i + 1) / total_files * 100
            progress_callback(progress)
    return OUTPUT_DIR


if __name__ == "__main__":
    rename_by_creation()
