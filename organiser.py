"""
file_organiser.py — Sort files in a directory by extension into subfolders.
Usage: python organiser.py --dir ~/Downloads
"""
import argparse
import shutil
from pathlib import Path

EXTENSION_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".ico"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".md", ".csv", ".xlsx"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "Video": [".mp4", ".mkv", ".mov", ".avi", ".webm"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".sh", ".json", ".yaml"],
}

def organise(directory: str, dry_run: bool = False) -> dict:
    base = Path(directory).expanduser().resolve()
    moved = {}
    for file in base.iterdir():
        if not file.is_file():
            continue
        ext = file.suffix.lower()
        folder = next((k for k, v in EXTENSION_MAP.items() if ext in v), "Other")
        dest_dir = base / folder
        dest = dest_dir / file.name
        moved.setdefault(folder, []).append(file.name)
        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(file), str(dest))
    return moved

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organise files by type")
    parser.add_argument("--dir", required=True, help="Directory to organise")
    parser.add_argument("--dry-run", action="store_true", help="Preview without moving")
    args = parser.parse_args()
    result = organise(args.dir, args.dry_run)
    for folder, files in result.items():
        print(f"{'[DRY RUN] ' if args.dry_run else ''}→ {folder}/: {', '.join(files)}")
