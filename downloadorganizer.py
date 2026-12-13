from pathlib import Path

download_dir = Path.home() / "Downloads"

directories = {
    "Video": [".wmv", ".mov", ".mp4", ".mpg", ".mpeg", ".mkv"],
    "Music": [".mp3", ".wav", ".flac", ".m4a", ".wma", ".msv"],
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
}

for file in download_dir.iterdir():
    if not file.is_file():
        continue  # skip folders, including the ones we create

    for folder, extensions in directories.items():
        if file.suffix.lower() in extensions:
            target_dir = download_dir / folder
            target_dir.mkdir(exist_ok=True)
            target = target_dir / file.name

            if target.exists():
                print(f"Skipped {file.name}: already in {folder}")
            else:
                file.rename(target)
                print(f"Moved {file.name} -> {folder}")
            break  # found its category, move to the next file
