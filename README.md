# File Organizer

A simple **File Organizer** built using Python. This project automatically organizes files into different folders based on their file extensions.

## Features

* Organize files automatically
* Create folders based on file types
* Move images into an Images folder
* Move documents into a Documents folder
* Move videos into a Videos folder
* Move music into a Music folder
* Move Python files into a Python Files folder
* Move other file types into an Others folder
* Check whether the selected folder exists

## Technologies Used

* Python
* OS Module
* Shutil Module
* File Handling

## Supported File Types

| File Type        | Folder       |
| ---------------- | ------------ |
| JPG, PNG, JPEG   | Images       |
| PDF, DOCX, TXT   | Documents    |
| MP4, MKV         | Videos       |
| MP3              | Music        |
| PY               | Python Files |
| Other extensions | Others       |

## How to Run

1. Make sure Python is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in Terminal or Command Prompt.
4. Run:

```bash
python file_organizer.py
```

5. Enter the path of the folder you want to organize.

Example:

```text
Enter Folder Path: D:\Downloads
```

The program then checks the folder, identifies the files, creates the required folders, and moves the files into their respective folders.

## Project Structure

```text
File-Organizer/
│
├── file_organizer.py
└── README.md
```

## Learning Outcomes

This project demonstrates:

* Working with files and folders
* Using Python's `os` module
* Using Python's `shutil` module
* Working with file extensions
* Creating directories using Python
* Moving files programmatically
* Basic automation using Python

## Author

Gaurav Patel
