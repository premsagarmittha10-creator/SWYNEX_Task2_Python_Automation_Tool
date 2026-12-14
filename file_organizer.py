from pathlib import Path
import shutil

FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".java", ".js", ".html", ".css", ".cpp", ".c", ".php"}
}


def get_category(file_path):
    extension = Path(file_path).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_available_path(destination):
    destination = Path(destination)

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


def scan_files(source_folder):
    source = Path(source_folder).expanduser().resolve()

    if not source.exists():
        raise FileNotFoundError("The selected folder does not exist.")

    if not source.is_dir():
        raise NotADirectoryError("The selected path is not a folder.")

    return sorted(
        (item for item in source.iterdir() if item.is_file()),
        key=lambda item: item.name.lower()
    )


def organize_files(source_folder, dry_run=True):
    source = Path(source_folder).expanduser().resolve()
    files = scan_files(source)
    results = []

    for file_path in files:
        category = get_category(file_path)
        target_folder = source / category
        target_path = get_available_path(target_folder / file_path.name)

        results.append({
            "file_name": file_path.name,
            "category": category,
            "source": str(file_path),
            "destination": str(target_path),
            "status": "Preview" if dry_run else "Pending"
        })

    if dry_run:
        return results

    for item in results:
        source_path = Path(item["source"])
        destination_path = get_available_path(item["destination"])

        try:
            destination_path.parent.mkdir(parents=True, exist_ok=True)
            destination_path = get_available_path(destination_path)
            shutil.move(str(source_path), str(destination_path))
            item["destination"] = str(destination_path)
            item["status"] = "Moved"
        except OSError as error:
            item["status"] = f"Failed: {error}"

    return results
