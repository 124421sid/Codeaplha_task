README.md

Task 3: Task Automation with Python Scripts

Project Title

Move All JPG Files from One Folder to Another

Objective

This Python script automates the task of moving all ".jpg" and ".jpeg" image files from a source folder to a destination folder. It creates the destination folder automatically, prevents duplicate file overwrites, and displays a summary after execution.

Features

- Moves ".jpg" and ".jpeg" files.
- Supports uppercase and lowercase file extensions.
- Automatically creates the destination folder if it does not exist.
- Prevents overwriting files with the same name.
- Displays moved and skipped file counts.
- Handles errors gracefully.

Technologies Used

- Python 3
- pathlib
- shutil

Project Structure

Task3/
│── move_jpg.py
│── source_images/
│   ├── image1.jpg
│   ├── image2.jpeg
│   ├── photo.png
│── jpg_files/
│   (Created automatically after running the script)
└── README.md

How to Run

1. Install Python 3.
2. Place all image files inside the "source_images" folder.
3. Save the script as "move_jpg.py".
4. Open a terminal in the project folder.
5. Run the command:
   python move_jpg.py
6. The ".jpg" and ".jpeg" files will be moved to the "jpg_files" folder.

Sample Output

Moved: image1.jpg --> image1.jpg
Moved: image2.jpeg --> image2.jpeg

========== SUMMARY ==========
Files moved   : 2
Files skipped : 1
Task completed successfully!

Key Concepts Used

- File Handling
- pathlib Module
- shutil Module
- Loops
- Conditional Statements
- Exception Handling

Author

Siddhant
