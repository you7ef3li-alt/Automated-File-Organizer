"""Automated File Organizer: sorts the files of a folder into subfolders by extension."""

import argparse
import logging
import shutil
from pathlib import Path

LOG_FILE = "organizer.log"


def setup_logging():
    """Send every message to both the console and a log file."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
        ],
    )


def folder_name(file):
    """Return the subfolder name for a file, e.g. 'photo.JPG' -> 'jpg'."""
    return file.suffix[1:].lower() or "no_extension"


def unique_path(destination, reserved):
    """Return a path that is not taken: report.txt -> report_1.txt -> report_2.txt."""
    candidate = destination
    counter = 1
    # 'reserved' holds names already planned in this run (needed for dry-run)
    while candidate.exists() or candidate.is_symlink() or candidate in reserved:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        counter += 1
    return candidate


def organize(target, dry_run=False):
    """Organize the files located directly inside 'target'."""
    if not target.is_dir():
        logging.error("Not a folder or does not exist: %s", target)
        return

    try:
        items = sorted(target.iterdir())
    except PermissionError:
        logging.error("No permission to read: %s", target)
        return

    # Never move this script or its own log file
    protected = {Path(__file__).resolve(), Path(LOG_FILE).resolve()}
    reserved = set()
    moved = failed = 0

    for file in items:
        try:
            # Skip folders, shortcuts (symlinks), hidden files and protected files
            if (file.is_symlink() or not file.is_file()
                    or file.name.startswith(".") or file.resolve() in protected):
                continue

            folder = target / folder_name(file)
            destination = unique_path(folder / file.name, reserved)
            reserved.add(destination)

            if dry_run:
                logging.info("[DRY RUN] %s: %s -> %s", file.name, file, destination)
            else:
                folder.mkdir(exist_ok=True)
                shutil.move(file, destination)
                logging.info("Moved %s: %s -> %s", file.name, file, destination)
            moved += 1
        except PermissionError:
            logging.error("No permission to move: %s", file)
            failed += 1
        except OSError as error:
            logging.error("Could not move %s: %s", file, error)
            failed += 1

    if moved == 0 and failed == 0:
        logging.info("Nothing to organize in: %s", target)
    else:
        label = "Would move" if dry_run else "Moved"
        logging.info("Done. %s: %d, Failed: %d", label, moved, failed)


def main():
    # Used when no folder is given (e.g. the Run button): test_folder next to this script
    default_folder = Path(__file__).resolve().parent / "test_folder"

    parser = argparse.ArgumentParser(description="Sort files into folders by extension.")
    parser.add_argument("directory", nargs="?", type=Path, default=default_folder,
                        help="folder to organize (default: test_folder)")
    parser.add_argument("--dry-run", action="store_true",
                        help="preview the changes without moving anything")
    args = parser.parse_args()

    setup_logging()
    if args.directory == default_folder:
        default_folder.mkdir(exist_ok=True)
    organize(args.directory.resolve(), args.dry_run)


if __name__ == "__main__":
    main()