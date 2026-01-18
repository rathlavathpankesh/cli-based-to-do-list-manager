           CLI-Based To-Do List Manager
Project Description

This project is a CLI-based To-Do List Manager developed using Python.
It allows users to manage their daily tasks through a menu-driven program.
The project stores task data using a JSON file so that tasks are not lost after the program exits.
This project was developed as part of my internship to practice Python fundamentals, file handling, and basic project structuring.

Features

1.Menu-driven command line interface
2.Add new tasks
3.View existing tasks
4.Mark tasks as completed
5.Delete tasks
6.Persistent storage using JSON
7.Handles invalid inputs safely

Technologies Used

1.Python 3
2.JSON (for persistent storage)
3.Command Line Interface (CLI)

Project Structure

todo_manager/
├── main.py
├── task_manager.py
├── storage.py
├── tasks.json
└── README.md

How to Run the Project

1.Make sure Python 3 is installed on your system
2.Open the terminal inside the project folder
3.Run the following command:
python main.py

How the Project Works

1.The program starts from main.py
2.Existing tasks are loaded from tasks.json
3.The user selects options from a menu
4.Task operations are handled in task_manager.py
5.All changes are saved using storage.py

What I Learned

1.Building a menu-driven CLI application
2.Structuring a Python project using multiple files
3.Using JSON for file-based data persistence
4.Implementing CRUD operations
5.Debugging and testing Python programs

Future Improvements

1.Add task filtering (pending/completed)
2.Add search functionality
3.Improve input validation

Author

This project was developed as part of an internship to improve understanding of Python programming and real-world application development.