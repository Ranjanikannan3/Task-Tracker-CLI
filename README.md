# Task Tracker CLI

A simple command-line task manager built with Python. Tasks are stored locally in a
`tasks.json` file. This project uses only Python's standard library—no external
packages are required.

## Features

- Add tasks
- Update task descriptions
- Delete tasks
- Mark tasks as `in-progress` or `done`
- List all tasks
- Filter tasks by status (`done`, `todo`, or `in-progress`)
- Automatically creates `tasks.json` if it does not exist

## Requirements

- Python 3.8 or newer

## Getting started

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run the commands below.

No `pip install` step is needed.

## Usage

Add a task:

```bash
python task_cli.py add "Buy groceries"
```

Update a task:

```bash
python task_cli.py update 1 "Buy groceries and cook dinner"
```

Delete a task:

```bash
python task_cli.py delete 1
```

Mark a task as in progress or done:

```bash
python task_cli.py mark-in-progress 1
python task_cli.py mark-done 1
```

List tasks:

```bash
python task_cli.py list
python task_cli.py list done
python task_cli.py list todo
python task_cli.py list in-progress
```

## Project structure

```text
task-tracker/
├── task_cli.py
├── tasks.json       # Created automatically when the app first runs
├── .gitignore
└── README.md
```

## Data format

Each task is stored as a JSON object with an ID, description, status, creation
timestamp, and last-updated timestamp.

## Notes

- Run commands from the project folder.
- Keep `tasks.json` if you want to preserve your task data.
- The `.gitignore` file excludes the local task data file from Git by default.
  Remove that ignore rule if you intentionally want to publish your personal tasks.

## License

This project is available under the MIT License. See [LICENSE](LICENSE).
