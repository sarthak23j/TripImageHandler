
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
import threading
import os
from Scripts import FileRenaming, HEICtoJPGRename
import shutil
import sys

class RenamerGUI:
    def __init__(self, master):
        self.master = master
        master.title("File Renamer")
        master.configure(bg="#2E2E2E")
        master.minsize(400, 250)

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TProgressbar", background="#4A4A4A", troughcolor="#2E2E2E", bordercolor="#2E2E2E", lightcolor="#4A4A4A", darkcolor="#4A4A4A")

        self.trip_name_label = tk.Label(master, text="Trip Name:", bg="#2E2E2E", fg="#FFFFFF")
        self.trip_name_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.trip_name_entry = tk.Entry(master, width=40, bg="#4A4A4A", fg="#FFFFFF", insertbackground="#FFFFFF")
        self.trip_name_entry.grid(row=0, column=1, padx=10, pady=10)

        self.trip_folder_label = tk.Label(master, text="Trip Folder:", bg="#2E2E2E", fg="#FFFFFF")
        self.trip_folder_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

        self.trip_folder_path = tk.StringVar()
        self.trip_folder_entry = tk.Label(master, textvariable=self.trip_folder_path, width=38, anchor="w", bg="#2E2E2E", fg="#FFFFFF")
        self.trip_folder_entry.grid(row=1, column=1, padx=10, pady=10)

        self.browse_button = tk.Button(master, text="Browse", command=self.browse_folder, bg="#4A4A4A", fg="#FFFFFF")
        self.browse_button.grid(row=1, column=2, padx=10, pady=10)

        self.start_button = tk.Button(master, text="Start Processing", command=self.start_processing_thread, bg="#4A4A4A", fg="#FFFFFF")
        self.start_button.grid(row=2, column=1, padx=10, pady=20)

        self.error_label = tk.Label(master, text="", fg="red", bg="#2E2E2E")
        self.error_label.grid(row=3, column=1, pady=5)
        self.error_label.grid_remove()

        self.status_label = tk.Label(master, text="", bg="#2E2E2E", fg="#FFFFFF")
        self.status_label.grid(row=2, column=1, padx=10, pady=20)
        self.status_label.grid_remove()

        self.progress = ttk.Progressbar(master, orient="horizontal", length=300, mode="determinate", style="TProgressbar")
        self.progress.grid(row=4, column=0, columnspan=3, padx=10, pady=10)
        self.progress.grid_remove()

        self.restart_button = tk.Button(master, text="Restart", command=self.restart_app, bg="#4A4A4A", fg="#FFFFFF")
        self.restart_button.grid(row=5, column=1, padx=10, pady=20)
        self.restart_button.grid_remove()

    def browse_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            # Get the last two components of the path
            path_components = []
            head = folder_selected
            while head and len(path_components) < 2:
                head, tail = os.path.split(head)
                if tail:
                    path_components.insert(0, tail)
                else:
                    path_components.insert(0, head) # For root directory
                    break
            
            displayed_path = os.path.join(*path_components)
            if len(folder_selected.split(os.sep)) > 2:
                displayed_path = "..." + os.sep + displayed_path

            self.trip_folder_path.set(displayed_path)
            self.full_trip_folder_path = folder_selected # Store the full path for processing
            self.error_label.grid_remove() # Hide error message if a folder is selected

    def start_processing_thread(self):
        trip_name = self.trip_name_entry.get()
        
        if not trip_name or not hasattr(self, 'full_trip_folder_path') or not self.full_trip_folder_path:
            self.error_label.config(text="Please fill all fields!")
            self.error_label.grid()
            return

        self.error_label.grid_remove() # Hide error message if all fields are filled
        self.start_button.grid_remove()
        self.restart_button.grid_remove()
        self.status_label.config(text="working on it...")
        self.status_label.grid()
        self.progress.grid()
        self.progress["value"] = 0
        
        self.processing_thread = threading.Thread(target=self.run_processing, args=(trip_name, self.full_trip_folder_path))
        self.processing_thread.start()
        self.master.after(100, self.check_thread)

    def check_thread(self):
        if self.processing_thread.is_alive():
            self.master.after(100, self.check_thread)
        else:
            self.status_label.config(text="Done! Folder is in Downloads!")
            self.progress.grid_remove()
            self.restart_button.grid()

    def update_progress(self, stage, value):
        if stage == 1: # FileRenaming
            self.progress["value"] = value / 2
        elif stage == 2: # HEICtoJPGRename
            self.progress["value"] = 50 + (value / 2)
        self.master.update_idletasks()

    def run_processing(self, trip_name, trip_folder):
        output_dir = None
        try:
            # 1. Rename files and get the output directory
            output_dir = FileRenaming.rename_by_creation(trip_name, trip_folder, progress_callback=lambda p: self.update_progress(1, p))
            
            # 2. Rename HEIC files and move to final destination
            downloads_path = os.path.join(os.path.expanduser('~'), 'Downloads')
            final_output_folder = os.path.join(downloads_path, f"{trip_name} Folder")
            HEICtoJPGRename.rename_heic_extension(final_output_folder, progress_callback=lambda p: self.update_progress(2, p))

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {e}")
        finally:
            # 3. Delete intermediary folder
            if output_dir and os.path.exists(output_dir):
                shutil.rmtree(output_dir)

    def restart_app(self):
        self.master.destroy()
        main()

import ctypes

def main():
    if sys.platform == 'win32':
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    root = tk.Tk()
    gui = RenamerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
