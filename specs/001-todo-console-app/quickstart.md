# Quickstart Guide: Todo Console App

**Date**: 2026-01-02
**Feature**: Todo Console App
**Phase**: Phase 1 - Quickstart Documentation

## Prerequisites

- Python 3.13+ installed on your system
- Basic command-line knowledge

## Setup

1. Clone or navigate to the project directory
2. Ensure Python 3.13+ is available in your environment

## Running the Application

Execute the main application file from the command line:

```bash
python src/cli/todo_cli.py
```

Or run with specific commands directly:

```bash
python src/cli/todo_cli.py add "My first todo item"
python src/cli/todo_cli.py list
python src/cli/todo_cli.py complete 1
```

## Basic Commands

### Add a Todo
```bash
python src/cli/todo_cli.py add "Buy groceries"
```

### View All Todos
```bash
python src/cli/todo_cli.py list
```

### Mark Todo as Complete
```bash
python src/cli/todo_cli.py complete 1
```

### Update Todo Description
```bash
python src/cli/todo_cli.py update 1 "Buy weekly groceries"
```

### Delete a Todo
```bash
python src/cli/todo_cli.py delete 1
```

## Example Workflow

1. Add a few todo items:
   ```bash
   python src/cli/todo_cli.py add "Complete project proposal"
   python src/cli/todo_cli.py add "Review code changes"
   python src/cli/todo_cli.py add "Update documentation"
   ```

2. View your todos:
   ```bash
   python src/cli/todo_cli.py list
   ```

3. Mark one as complete:
   ```bash
   python src/cli/todo_cli.py complete 1
   ```

4. View updated list:
   ```bash
   python src/cli/todo_cli.py list
   ```

## Expected Output Format

Todos will be displayed in the format:
```
ID | Status    | Description
---|-----------|-------------------
1  | COMPLETE  | Buy groceries
2  | PENDING   | Walk the dog
3  | PENDING   | Call mom
```