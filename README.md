# Automated File Organizer

A small Python command-line tool that organizes the files in a folder into subfolders named after their file extensions. For example, `photo.JPG` goes into `jpg/`, while files without an extension go into `no_extension/`.

## Features

- Sorts files by extension (case-insensitive).
- Keeps files with the same name safe by choosing a numbered name such as `report_1.txt` when needed.
- Supports a dry run so you can preview changes before moving files.
- Skips subfolders, hidden files, symbolic links, the script itself, and its log file.
- Reports actions and errors in the console and in `organizer.log`.

## Requirements

- Python 3.8 or newer
- No third-party packages required

## Usage

Run the script with the folder you want to organize:

```bash
python organizer.py "C:/path/to/folder"
```

Preview the planned moves first:

```bash
python organizer.py "C:/path/to/folder" --dry-run
```

If you omit the folder, the script uses a `test_folder` beside `organizer.py` and creates it if needed:

```bash
python organizer.py
```

## Example

Before:

```text
my_files/
├── photo.JPG
├── notes.txt
└── LICENSE
```

After running the organizer:

```text
my_files/
├── jpg/
│   └── photo.JPG
├── txt/
│   └── notes.txt
└── no_extension/
    └── LICENSE
```

## Safety note

This tool moves files. Use `--dry-run` to review the planned changes before running it on important folders.
