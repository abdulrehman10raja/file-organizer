# File Organizer

A command-line tool that organizes files in a folder into subfolders by type.

## Installation

```bash
git clone https://github.com/abdulrehman10raja/file-organizer.git
cd file-organizer
python -m venv venv
venv\Scripts\Activate.ps1
pip install -e .
```

## Usage

Preview what would happen (no files moved):
```bash
organize /path/to/folder --dry-run
```

Actually organize the folder:
```bash
organize /path/to/folder
```

## Categories

| Category  | Extensions                        |
|-----------|-----------------------------------|
| Images    | .jpg .jpeg .png .gif .svg .webp   |
| Documents | .pdf .docx .doc .txt .xlsx .pptx  |
| Code      | .py .js .html .css .json .ts      |
| Videos    | .mp4 .mov .avi .mkv               |
| Audio     | .mp3 .wav .flac                   |
| Archives  | .zip .rar .tar .gz                |
| Others    | anything unrecognized             |

## Project Structure

```
file-organizer/
  main.py              # CLI entry point (argparse)
  pyproject.toml       # Package config and install entry point
  organizer/
    classifier.py      # Extension to category mapping
    mover.py           # File scanning and moving logic
```

## How it works

1. Scans all files in the given folder (ignores subfolders)
2. Classifies each file by its extension
3. Creates category subfolders if they don't exist
4. Moves each file into its category subfolder
5. Prints a summary of what was moved
