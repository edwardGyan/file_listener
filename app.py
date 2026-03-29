import time
import shutil
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Folder to watch
WATCH_DIR = os.path.expanduser("~/Downloads")

# Extension → folder mapping
EXTENSION_MAP = {
    "pdf": "PDFs",
    "mp4": "Videos",
    "mkv": "Videos",
    "jpg": "Images",
    "jpeg": "Images",
    "png": "Images",
    "gif": "Images",
    "mp3": "Audio",
    "wav": "Audio",
    "zip": "Archives",
    "rar": "Archives",
    "exe": "Programs",
}

class FileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        time.sleep(1)  # wait for file to finish downloading

        file_path = event.src_path
        filename = os.path.basename(file_path)

        # Get extension
        ext = filename.split(".")[-1].lower()

        # Determine destination folder
        folder_name = EXTENSION_MAP.get(ext, "Others")
        destination_folder = os.path.join(WATCH_DIR, folder_name)

        # Create folder if it doesn't exist
        os.makedirs(destination_folder, exist_ok=True)

        destination_path = os.path.join(destination_folder, filename)

        try:
            shutil.move(file_path, destination_path)
            print(f"Moved: {filename} → {folder_name}")
        except Exception as e:
            print(f"Error moving {filename}: {e}")

if __name__ == "__main__":
    event_handler = FileHandler()
    observer = Observer()
    observer.schedule(event_handler, WATCH_DIR, recursive=False)

    observer.start()
    print(f"Watching {WATCH_DIR}...")

    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()