from Scripts import FileRenaming
from Scripts import HEICtoJPGRename
import shutil
import os

if __name__ == "__main__":
    # choice = input("Run in GUI mode? (y/n): ").lower()
    if True:
        import gui
        root = gui.tk.Tk()
        app = gui.RenamerGUI(root)
        root.mainloop()
    # else:
    #     TripName = input("Enter Trip Name : ")
    #     TripFolder = input("Enter trip folder to work on (absolute path) : ")

    #     print("Starting file renaming process...")
    #     FileRenaming.rename_by_creation(TripName, TripFolder)
    #     print("File renaming process finished.")

    #     final_output_folder = os.path.join(os.path.expanduser('~'), 'Downloads', f"{TripName} Folder")
    #     print("\nRenaming HEIC files to JPG...")
    #     HEICtoJPGRename.rename_heic_extension(final_output_folder)
    #     print("Finished renaming HEIC files.")

    #     output_folder_path = './Output'
    #     if os.path.exists(output_folder_path):
    #         shutil.rmtree(output_folder_path)
    #         print(f"\nDeleted intermediary folder: {output_folder_path}")

    #     print("\nAll tasks completed.")
