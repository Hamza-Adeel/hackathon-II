# CLI Contracts: Todo Console App

**Date**: 2026-01-02
**Feature**: Todo Console App
**Phase**: Phase 1 - Contract Definition

## Command Interface Specifications

### Add Command
- **Command**: `python todo.py add "description text"`
- **Input**: Todo description as string argument
- **Success Response**: "Todo added successfully with ID: X"
- **Error Response**: "Error: Description cannot be empty"
- **State Change**: New todo item added to in-memory list with pending status

### List/View Command
- **Command**: `python todo.py list` or `python todo.py view`
- **Input**: No additional arguments required
- **Success Response**: Formatted list of all todos with ID, description, and status
- **Error Response**: "No todos found"
- **State Change**: None (read-only operation)

### Complete Command
- **Command**: `python todo.py complete 1` (where 1 is the todo ID)
- **Input**: Todo ID as integer argument
- **Success Response**: "Todo ID X marked as complete"
- **Error Response**: "Error: Todo with ID X not found"
- **State Change**: Todo item status updated to completed

### Update Command
- **Command**: `python todo.py update 1 "new description"`
- **Input**: Todo ID as integer and new description as string
- **Success Response**: "Todo ID X updated successfully"
- **Error Response**: "Error: Todo with ID X not found"
- **State Change**: Todo item description updated

### Delete Command
- **Command**: `python todo.py delete 1` (where 1 is the todo ID)
- **Input**: Todo ID as integer argument
- **Success Response**: "Todo ID X deleted successfully"
- **Error Response**: "Error: Todo with ID X not found"
- **State Change**: Todo item removed from in-memory list

## Data Format Contracts

### Todo Item Format
```
{
  "id": integer,
  "description": string,
  "completed": boolean,
  "created_at": string (ISO 8601 timestamp)
}
```

### Error Response Format
```
{
  "error": string,
  "code": string
}
```