# SWYNEX Task 2 - Python File Organizer

## Project overview

This application organizes files in a selected folder into separate folders based on their file extensions. It also creates a CSV report showing which files were moved and where they were placed.

## Features

- Scans files in a selected folder.
- Groups images, documents, spreadsheets, presentations, videos, audio, archives, and code files.
- Places unrecognized file types in an `Others` folder.
- Shows a preview before moving files.
- Asks for confirmation before making changes.
- Avoids overwriting files when a filename already exists.
- Creates a CSV report after the organization is complete.
- Handles invalid folder paths and file operation errors.

## Requirements

- Python 3.8 or later
- No third-party packages required

## Project files

- `main.py` - application flow and user interaction
- `file_organizer.py` - file scanning, categorization, and moving logic
- `README.md` - project instructions
- `requirements.txt` - external package requirements

## How to run

1. Open this project folder in VS Code.
2. Open the terminal in that folder.
3. Run:

```bash
python main.py
```

On Windows, you can also run:

```bash
py main.py
```

4. Enter the full path of the folder you want to organize.
5. Review the preview.
6. Enter `y` to move the files, or `n` to cancel.

## Example

Before:

```text
SampleFiles/
    photo.jpg
    notes.pdf
    music.mp3
    data.xlsx
    script.py
```

After:

```text
SampleFiles/
    Images/
        photo.jpg
    Documents/
        notes.pdf
    Audio/
        music.mp3
    Spreadsheets/
        data.xlsx
    Code/
        script.py
```

The application saves `organization_report.csv` in the project folder after a run that proceeds to the organization step.

## Safety notes

- The application only scans files directly inside the selected folder; it does not scan nested folders.
- It previews the planned changes before moving files.
- It only moves files after the user confirms.
- Existing files are not overwritten. A number is added to the new filename when needed.
- Test with copies of files before organizing important folders.

## Testing checklist

- Test with different file extensions.
- Test with an empty folder.
- Test with a folder path that does not exist.
- Test by declining the confirmation prompt.
- Test with two files that have the same name in a category folder.
- Open `organization_report.csv` and check the operation results.
