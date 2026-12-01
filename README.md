# Task 1 — Automated File Organizer

## Objective
Automatically organize files in a selected folder into subfolders such as Images, Documents, Videos, Audio, Archives, and Others.

## Features
- Categorizes files by extension.
- Supports a dry-run preview (default) before moving anything.
- Creates destination folders when needed.
- Avoids overwriting files by adding a numbered suffix.
- Can organize a folder supplied as a command-line argument.

## Run
```bash
python organizer.py "C:/Users/YourName/Downloads"
```
Preview is the default. To actually move files:
```bash
python organizer.py "C:/Users/YourName/Downloads" --apply
```

## Safety
Try it first on a test folder containing copies of files. The script does not recurse into subfolders and skips folders.
