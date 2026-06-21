import os
import shutil
from organizer.classifier import classify


def move_files(source: str, dry_run: bool = False) -> dict:
    """Scan source folder and move files into category subfolders.

    Args:
        source: Path to the folder to organize.
        dry_run: If True, print actions without moving anything.

    Returns:
        A dictionary mapping category names to file counts.
    """
    if not os.path.isdir(source):
        print(f"Error: '{source}' is not a valid folder path.")
        return {}

    summary: dict[str, int] = {}

    for filename in os.listdir(source):
        filepath = os.path.join(source, filename)

        if not os.path.isfile(filepath):
            continue

        category = classify(filename)
        destination_folder = os.path.join(source, category)
        destination_path = os.path.join(destination_folder, filename)

        if dry_run:
            print(f"[DRY RUN] '{filename}' → {category}/")
        else:
            try:
                os.makedirs(destination_folder, exist_ok=True)
                shutil.move(filepath, destination_path)
                print(f"Moved '{filename}' → {category}/")
            except PermissionError:
                print(f"Error: permission denied when moving '{filename}'. Skipping.")

        summary[category] = summary.get(category, 0) + 1

    return summary
