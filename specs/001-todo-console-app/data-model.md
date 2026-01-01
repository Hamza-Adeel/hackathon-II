# Data Model: Todo Console App

**Date**: 2026-01-02
**Feature**: Todo Console App
**Phase**: Phase 1 - Data Modeling

## Todo Item Entity

### Properties
- **id**: Integer - Sequential identifier assigned when item is created
- **description**: String - Text description of the todo item
- **completed**: Boolean - Status indicating if the item is completed (default: False)
- **created_at**: String - Timestamp when the item was created (ISO format)

### Validation Rules
- **description**: Must not be empty or contain only whitespace
- **id**: Must be unique within the current session
- **completed**: Must be a boolean value (True/False)

### State Transitions
- **Pending → Complete**: When user marks item as complete
- **Complete → Pending**: When user marks item as incomplete (if this feature is implemented)

## Todo List Collection

### Properties
- **items**: List of TodoItem objects
- **next_id**: Integer - The next available ID to assign to new items

### Operations
- **add_item(description)**: Creates new TodoItem with next available ID
- **get_item(id)**: Retrieves item by ID
- **update_item(id, description)**: Updates item description
- **complete_item(id)**: Marks item as completed
- **delete_item(id)**: Removes item from list
- **get_all_items()**: Returns all items in the list