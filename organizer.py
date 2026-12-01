"""Organize files in one folder by extension. Preview changes unless --apply is used."""
from pathlib import Path
import argparse
import shutil

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".java", ".c", ".cpp", ".js", ".html", ".css", ".sql"},
}

def category_for(file_path: Path) -> str:
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"

def unique_destination(destination: Path) -> Path:
    """Return a non-existing path rather than overwriting an existing file."""
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1

def organize(folder: Path, apply_changes: bool = False) -> None:
    if not folder.exists() or not folder.is_dir():
        raise ValueError(f"Folder does not exist or is not a directory: {folder}")

    files = [item for item in folder.iterdir() if item.is_file()]
    if not files:
        print("No files found to organize.")
        return

    action = "MOVING" if apply_changes else "PREVIEW"
    print(f"\n{action}: {folder.resolve()}\n")

    for item in files:
        category = category_for(item)
        target_folder = folder / category
        destination = unique_destination(target_folder / item.name)
        print(f"{item.name}  ->  {category}/{destination.name}")

        if apply_changes:
            target_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination))

    if not apply_changes:
        print("\nPreview only. Add --apply to move the files.")
    else:
        print("\nOrganization complete.")

def main():
    parser = argparse.ArgumentParser(description="Sort files into folders by type.")
    parser.add_argument("folder", help="Folder whose files should be organized")
    parser.add_argument(
        "--apply", action="store_true",
        help="Actually move files (without this option, only preview)"
    )
    args = parser.parse_args()

    try:
        organize(Path(args.folder).expanduser(), args.apply)
    except (OSError, ValueError) as error:
        print(f"Error: {error}")

if __name__ == "__main__":
    main()
