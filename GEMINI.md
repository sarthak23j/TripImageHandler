# Project Overview: FileNameChange

This project provides a Python script to organize and rename media files (images and videos) based on their embedded creation date metadata. It reads files from an `Input` directory, extracts the creation date, renames them to a standardized format, and copies them to an `Output` directory, leaving the original `Input` files untouched.

## Features

*   Extracts creation date from image (JPG/JPEG, HEIC/HEIF) EXIF metadata.
*   Extracts creation date from video (MP4/MOV) metadata using `hachoir`.
*   **Renames files to "YYYY-MM-DD-Goa-001.extension" format, where '001' is a zero-padded sequential number for files created on the same day, ordered by their exact creation time.**
*   Prepends "V-" to the filename for video files (e.g., "V-YYYY-MM-DD-Goa-001.mp4").
*   Copies processed files to an `Output` directory, preserving original files in `Input`.
*   Creates a new output directory named after the user-provided `FolderName` for the final organized files, including HEIC files renamed to JPG.
*   Copies files directly to the `Output` directory with their original names if creation date metadata cannot be reliably extracted.

## Setup and Installation

To run this script, you need Python 3 installed. Additionally, you need to install the following Python libraries:

```bash
pip install Pillow hachoir pyheif
```

## Usage

1.  **Place your media files:** Put all the `.jpg`, `.jpeg`, `.heic`, `.heif`, `.mp4`, and `.mov` files you want to process into the `Input` directory within this project's root.
2.  **Run the script:** Execute the Python script from the project's root directory:

    ```bash
    python main.py
    ```

3.  **Check the output:** The renamed and organized files will be available in a new directory named after your `FolderName` input, created within the project's root.

## Project Structure

*   `Input/`: Directory where your original media files should be placed.
*   `Output/`: Directory where the renamed files will be copied.
*   `main.py`: The main Python script that orchestrates the renaming and copying process.
*   `Scripts/`: Contains helper scripts for file renaming and HEIC to JPG conversion.
*   `GEMINI.md`: This documentation file.

## Error Handling

*   If a file's creation date metadata cannot be found, the script will print a warning and copy the file directly to the `Output` directory with its original filename. This ensures all files are processed and moved to the `Output` folder.