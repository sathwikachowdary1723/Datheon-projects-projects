import os
import shutil
from pathlib import Path

EXTENSION_CATEGORIES = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".rtf": "Documents",
    ".odt": "Documents",
    ".xls": "Documents",
    ".xlsx": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".csv": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".svg": "Images",
    ".webp": "Images",

    # Videos
    ".mp4": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".mkv": "Videos",
    ".wmv": "Videos",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",

    # Code
    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".java": "Code",
    ".c": "Code",
    ".cpp": "Code",
    ".json": "Code",
}


def unique_destination(destination):
    """Return a destination path that does not overwrite an existing file."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        new_name = f"{destination.stem}_{counter}{destination.suffix}"
        candidate = destination.with_name(new_name)
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(folder):
    moved = 0
    skipped = 0
    failed = 0

    try:
        entries = list(os.scandir(folder))
    except (PermissionError, OSError) as error:
        print(f"Could not read folder: {error}")
        return

    for entry in entries:
        # Only organize files directly inside the selected folder.
        if not entry.is_file(follow_symlinks=False):
            continue

        source = Path(entry.path)
        category = EXTENSION_CATEGORIES.get(source.suffix.lower(), "Others")
        category_folder = folder / category

        try:
            category_folder.mkdir(exist_ok=True)
            destination = unique_destination(category_folder / source.name)
            shutil.move(str(source), str(destination))
            print(f"Moved: {source.name} -> {category}/{destination.name}")
            moved += 1

        except FileExistsError:
            print(f"Skipped: {source.name} (destination already exists)")
            skipped += 1
        except PermissionError as error:
            print(f"Permission denied: {source.name} ({error})")
            failed += 1
        except OSError as error:
            print(f"Could not move {source.name}: {error}")
            failed += 1

    print("\nOrganization complete.")
    print(f"Files moved:   {moved}")
    print(f"Files skipped: {skipped}")
    print(f"Files failed:  {failed}")


def main():
    folder_text = input("Folder to organize: ").strip().strip('"')
    folder = Path(folder_text).expanduser()

    if not folder.exists():
        print("That folder does not exist.")
        return

    if not folder.is_dir():
        print("Please enter a folder path, not a file path.")
        return

    organize_folder(folder)


if __name__ == "__main__":
    main()