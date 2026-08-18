# Internship-your-own-project
# Smart File Organizer

A simple Python automation tool that automatically organizes files into different folders based on their file extensions.

## Project Overview

The Smart File Organizer helps keep folders clean and organized.

Instead of manually moving files into different folders, the program automatically detects the file type and moves it into the appropriate category.

For example:

Before:

test_files/
├── photo.jpg
├── resume.pdf
├── song.mp3
├── movie.mp4
├── notes.txt
└── backup.zip

After:

test_files/
├── Images/
│   └── photo.jpg
│
├── Documents/
│   ├── resume.pdf
│   └── notes.txt
│
├── Music/
│   └── song.mp3
│
├── Videos/
│   └── movie.mp4
│
└── Archives/
    └── backup.zip

## Features

- Automatically organizes files
- Supports multiple file categories
- Handles unknown file types
- Prevents duplicate filenames
- Creates folders automatically
- Handles invalid folder paths
- Handles permission errors
- Displays a summary after organizing
- Uses only Python standard libraries

## Supported Categories

### Images

- JPG
- JPEG
- PNG
- GIF
- BMP
- SVG
- WEBP

### Documents

- PDF
- DOC
- DOCX
- TXT
- XLS
- XLSX
- PPT
- PPTX
- CSV

### Videos

- MP4
- MKV
- AVI
- MOV
- WMV
- FLV

### Music

- MP3
- WAV
- FLAC
- AAC
- OGG
- M4A

### Archives

- ZIP
- RAR
- 7Z
- TAR
- GZ

### Programs

- EXE
- MSI
- DEB
- APK

Unknown file types are placed inside the `Others` folder.

## Technologies Used

- Python 3
- pathlib
- shutil

No external packages are required.

## How to Run

### 1. Clone or download the project

Open the project folder in VS Code.

### 2. Open the terminal

In VS Code:

Terminal → New Terminal

### 3. Run the program

```bash
python organizer.py
