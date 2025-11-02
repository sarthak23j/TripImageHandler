# Trip Image Handler

This application helps you organize and rename your trip photos and videos into a clean, chronological format.

## Features

- **GUI or CLI:** Run the application with a user-friendly graphical interface or through the command line.
- **Flexible Input:** Select any folder on your computer containing your trip's media.
- **Smart Renaming:** Files are renamed based on their creation date, ensuring a chronological order.
- **Video Support:** Handles both photos (JPG, JPEG, HEIC) and videos (MP4, MOV).
- **HEIC to JPG Conversion:** Automatically converts HEIC files to JPG for better compatibility.
- **Organized Output:** The final, organized files are saved in a new folder within your "Downloads" directory, named after your trip.

## Setup

1. **Install Python:** Make sure you have Python 3 installed on your system.
2. **Install Dependencies:** Open a terminal or command prompt and run the following command:
   ```bash
   pip install Pillow pymediainfo pillow-heif
   ```

## Usage

### GUI Mode

1. Run the application:
   ```bash
   python main.py
   ```
2. When prompted, choose to run in GUI mode by typing 'y' and pressing Enter.
3. In the GUI window:
   - Enter a name for your trip.
   - Click "Browse" to select the folder containing your trip's media.
   - Click "Start Processing" to begin.

### Command-Line Mode

1. Run the application:
   ```bash
   python main.py
   ```
2. When prompted, choose to run in command-line mode by typing 'n' and pressing Enter.
3. Follow the on-screen prompts to provide the trip name and the absolute path to your media folder.
