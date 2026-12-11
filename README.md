# File and Folder Handling

A simple interactive Python console application for creating, viewing, updating, and deleting files and folders.

## Features

- Create, rename, and delete folders
- Create, read, append to, overwrite, rename, and delete files
- List files and folders in the current directory and its subdirectories
- Handle invalid menu input

## Requirements

- Python 3.6 or newer

No external packages are required.

## Getting Started

Open a terminal in this directory and run:

```powershell
python main.py
```

## Menu Options

| Option | Action |
|---|---|
| 1 | Create a folder |
| 2 | List files and folders |
| 3 | Rename a folder |
| 4 | Delete a folder |
| 5 | Create a file |
| 6 | Read a file |
| 7 | Rename or modify a file |
| 8 | Delete a file |
| 0 | Exit the program |

## Usage Notes

- Folder and file names are resolved relative to the directory containing `main.py`.
- Enter an existing folder or file name when renaming or deleting it.
- Renaming is blocked if the destination name already exists.
- Text files are created and read using UTF-8 encoding.
- Deleting a folder removes the folder and all of its contents.

## Example

```text
Options:
1. Create a Folder
2. Read files and folders
3. Update the folder
4. Delete the folder
5. Create a file
6. Read a file
7. Update a file
8. Delete a file
0. Exit the program

Enter your option: 5
```
