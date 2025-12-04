# Development Guide

## Getting Started

### Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses standard library only)

### Setup

1. Clone or download the repository
2. No installation needed - script is ready to run

### Running the Script

```bash
python src/organizer.py
```

## Code Structure

### Main Components

#### `DOWNLOADS_DIR`
- Configurable path to the target Downloads folder
- Uses `pathlib.Path` for cross-platform compatibility

#### `FILE_TYPES`
- Dictionary mapping categories to file extensions
- Easy to extend with new categories

#### `get_category(extension)`
- Takes a file extension as input
- Returns the appropriate category name
- Returns "Others" for unrecognized extensions

#### `organize_downloads()`
- Main function that performs the organization
- Handles file moving, duplicate resolution, and reporting

## Testing

### Manual Testing

1. Create a test folder structure:
   ```
   TestDownloads/
   ├── test.jpg
   ├── document.pdf
   ├── video.mp4
   └── archive.zip
   ```

2. Update `DOWNLOADS_DIR` to point to `TestDownloads`

3. Run the script and verify files are organized correctly

### Test Cases to Verify

- [ ] Files are moved to correct categories
- [ ] Duplicate files are renamed with `_1`, `_2`, etc.
- [ ] Subdirectories are not processed
- [ ] Unknown file types go to "Others"
- [ ] Summary report is accurate

## Debugging

### Common Issues

**"Folder not found" error**
- Verify `DOWNLOADS_DIR` path is correct
- Check folder exists and is accessible

**Files not moving**
- Check file permissions
- Verify files are not locked by another process

**Duplicate handling not working**
- Ensure target folder has write permissions

## Code Style

- Follow PEP 8 conventions
- Use meaningful variable names
- Keep functions focused and single-purpose
- Add comments for complex logic

## Contributing

When adding features:
1. Test thoroughly with various file types
2. Handle edge cases (permissions, locked files, etc.)
3. Update documentation
4. Maintain backward compatibility
