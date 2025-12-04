# Downloads Folder Organizer

## Overview

A Python utility that automatically organizes files in a Downloads folder by categorizing them into subdirectories based on file extensions. This eliminates the need for manual file organization and keeps your Downloads folder clean and structured.

## Project Structure

```
.
├── src/
│   └── organizer.py       # Main script with organization logic
├── Downloads/             # Target folder to organize
├── README.md              # User-facing documentation
└── .kiro/                 # Project documentation
    └── PROJECT.md         # This file
```

## Features

- **Automatic Categorization**: Files are sorted into predefined categories
- **Duplicate Handling**: Automatically renames files if duplicates exist
- **Summary Report**: Displays count of files moved per category
- **Safe Operations**: Only moves files, preserves directory structure

## File Categories

The script organizes files into the following categories:

- **Images**: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.svg`
- **Documents**: `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, `.txt`
- **Videos**: `.mp4`, `.mkv`, `.mov`, `.avi`
- **Music**: `.mp3`, `.wav`, `.flac`
- **Archives**: `.zip`, `.rar`, `.7z`
- **Others**: Any file type not matching above categories

## Technical Details

### Dependencies

- Python 3.x (standard library only)
- `os`, `shutil`, `pathlib` modules

### Configuration

The target directory is configured in `src/organizer.py`:

```python
DOWNLOADS_DIR = Path.home() / "Desktop" / "downloadsOrganizer" / "Downloads"
```

To change the target folder, modify the `DOWNLOADS_DIR` variable.

### How It Works

1. Scans all files in the configured Downloads directory
2. Skips subdirectories (only processes files)
3. Determines category based on file extension
4. Creates category folders if they don't exist
5. Moves files to appropriate category folder
6. Handles naming conflicts by appending `_1`, `_2`, etc.
7. Prints summary of operations

## Usage

```bash
python src/organizer.py
```

## Extending the Script

### Adding New File Types

Edit the `FILE_TYPES` dictionary in `src/organizer.py`:

```python
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "YourCategory": [".ext1", ".ext2"],
    # ...
}
```

### Changing Target Directory

Modify the `DOWNLOADS_DIR` variable to point to your desired folder.

## Safety Considerations

- The script uses `shutil.move()` which physically moves files
- Always test on a backup folder first
- Existing subdirectories in Downloads are not processed
- Files are never deleted, only moved

## Future Enhancements

Potential improvements:
- Command-line arguments for custom directories
- Configuration file support
- Undo functionality
- Scheduling/automation support
- Logging to file
- Dry-run mode
