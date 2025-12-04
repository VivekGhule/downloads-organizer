import os
import shutil
from pathlib import Path


DOWNLOADS_DIR = Path.home() / "Desktop" / "downloadsOrganizer" / "Downloads"


FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Music": [".mp3", ".wav", ".flac"],
    "Archives": [".zip", ".rar", ".7z"],
}

def get_category(extension):
    extension = extension.lower()
    for category, ext_list in FILE_TYPES.items():
        if extension in ext_list:
            return category
    return "Others"

def organize_downloads():
    if not DOWNLOADS_DIR.exists():
        print("Folder not found:", DOWNLOADS_DIR)
        return

    moved_count = {}

    for item in DOWNLOADS_DIR.iterdir():
        if item.is_dir():
            continue

        ext = item.suffix
        category = get_category(ext)

        target_folder = DOWNLOADS_DIR / category
        target_folder.mkdir(exist_ok=True)

        target_path = target_folder / item.name

        if target_path.exists():
            base = item.stem
            ext = item.suffix
            i = 1
            while True:
                new_name = f"{base}_{i}{ext}"
                new_target = target_folder / new_name
                if not new_target.exists():
                    target_path = new_target
                    break
                i += 1

        shutil.move(str(item), str(target_path))
        moved_count[category] = moved_count.get(category, 0) + 1

    print("Organization complete.")
    if not moved_count:
        print("No files were moved.")
    else:
        print("Summary:")
        for category, count in moved_count.items():
            print(f"  {category}: {count} file(s)")

if __name__ == "__main__":
    organize_downloads()
