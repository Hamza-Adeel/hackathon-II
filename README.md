# Todo Console App

A simple in-memory todo console application built with Python standard library only.

## Features

- Add todo items
- View all todo items
- Mark todo items as complete
- Update todo item descriptions
- Delete todo items
- All data stored in memory (no persistence)
- Interactive menu mode for easy use
- Command-line mode for scripting

## Requirements

- Python 3.13+
- UV package manager (optional, for dependency management)

## Usage

### Interactive Mode (Recommended)
Run the interactive menu system:
```bash
python main.py
```
or with UV:
```bash
uv run main.py
```

The interactive mode provides a menu-driven interface where you can:
- Create: Add new todo items
- Read: View all todo items
- Update: Modify existing todo descriptions
- Done: Mark items as complete
- Delete: Remove todo items

### Command-line Mode
For command-line usage (original interface):

#### Add a todo item:
```bash
python src/cli/todo_cli.py add "Your todo description"
```

#### List all todo items:
```bash
python src/cli/todo_cli.py list
```
or
```bash
python src/cli/todo_cli.py view
```

#### Mark a todo as complete:
```bash
python src/cli/todo_cli.py complete 1
```

#### Update a todo description:
```bash
python src/cli/todo_cli.py update 1 "New description"
```

#### Delete a todo:
```bash
python src/cli/todo_cli.py delete 1
```

## Example Workflow

### Interactive Mode:
1. Run `python main.py`
2. Choose option 1 to create a new todo
3. Enter "Buy groceries"
4. Choose option 2 to read all todos
5. Choose option 4 to mark a todo as complete
6. Choose option 6 to exit

### Command-line Mode:
```bash
# Add some todos
python src/cli/todo_cli.py add "Buy groceries"
python src/cli/todo_cli.py add "Walk the dog"

# View todos
python src/cli/todo_cli.py list

# Mark one as complete
python src/cli/todo_cli.py complete 1

# Update a description
python src/cli/todo_cli.py update 2 "Walk the cat"

# Delete a todo
python src/cli/todo_cli.py delete 2
```

## Architecture

The application follows a clean architecture pattern:

- `src/models/` - Data models (TodoItem)
- `src/services/` - Business logic (TodoService)
- `src/cli/` - Command-line interface
- `src/lib/` - Utilities (validation, logging)
- `main.py` - Interactive menu interface
- `tests/` - Unit and contract tests

## Package Management with UV

This project supports UV package manager. To install dependencies:
```bash
uv sync
```

To run the interactive app with UV:
```bash
uv run main.py
```

To run the CLI app with UV:
```bash
uv run src/cli/todo_cli.py list
```

## Testing

Run the integration test:
```bash
python integration_test.py
```

Run unit tests:
```bash
python tests/unit/test_todo_item.py
python tests/unit/test_todo_service.py
python tests/unit/test_complete_functionality.py
python tests/unit/test_update_functionality.py
python tests/unit/test_delete_functionality.py
```