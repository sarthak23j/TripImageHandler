import os
import shutil
from pathlib import Path


def rename_heic_extension(FolderName, progress_callback=None):
    INPUT_FOLDER = Path("./Output")
    OUTPUT_FOLDER = Path(FolderName)

    OUTPUT_FOLDER.mkdir(exist_ok=True)
    files = list(INPUT_FOLDER.iterdir())
    total_files = len(files)
    for i, file in enumerate(files):
        if not file.is_file():
            continue

        ext = file.suffix.lower()

        # If HEIC/HEIF → rename to .jpg
        if ext in [".heic", ".heif"]:
            new_name = file.stem + ".jpg"
            target_path = OUTPUT_FOLDER / new_name
            print(f"Renaming extension: {file.name} → {new_name}")
            shutil.copy2(file, target_path)
        else:
            # Copy all other files unchanged
            target_path = OUTPUT_FOLDER / file.name
            print(f"Copying: {file.name}")
            shutil.copy2(file, target_path)

        if progress_callback:
            progress = (i + 1) / total_files * 100
            progress_callback(progress)

if __name__ == "__main__":
    rename_heic_extension()
