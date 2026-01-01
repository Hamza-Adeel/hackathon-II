'''
TodoService for the Todo Console App
Handles all business logic for todo operations with in-memory storage
'''

from typing import List, Optional
import sys
import os

# Add the src directory to the Python path
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from models.todo_item import TodoItem
from lib.validation import validate_description, validate_todo_id
from lib.logging import app_logger


class TodoService:
    '''
    Core business logic for todo operations with in-memory storage
    '''
    def __init__(self):
        self.items: List[TodoItem] = []
        self.next_id = 1
        app_logger.info("TodoService initialized")

    def add_item(self, description: str) -> TodoItem:
        '''
        Creates new TodoItem with next available ID
        '''
        # Validate description
        if not validate_description(description):
            app_logger.warning(f"Failed to add item: description validation failed")
            raise ValueError("Description cannot be empty or contain only whitespace")

        # Create the new item
        todo_item = TodoItem(
            id=self.next_id,
            description=description.strip()
        )

        # Add to the list and increment next_id
        self.items.append(todo_item)
        self.next_id += 1
        app_logger.info(f"Added new todo item with ID: {todo_item.id}, description: '{todo_item.description}'")

        return todo_item

    def get_item(self, item_id: int) -> Optional[TodoItem]:
        '''
        Retrieves item by ID
        '''
        if not validate_todo_id(item_id):
            app_logger.warning(f"Failed to get item: invalid ID {item_id}")
            return None

        for item in self.items:
            if item.id == item_id:
                app_logger.info(f"Retrieved todo item with ID: {item.id}")
                return item
        app_logger.warning(f"Failed to get item: item with ID {item_id} not found")
        return None

    def update_item(self, item_id: int, description: str) -> Optional[TodoItem]:
        '''
        Updates item description
        '''
        # Validate inputs
        if not validate_todo_id(item_id):
            app_logger.warning(f"Failed to update item: invalid ID {item_id}")
            raise ValueError("Invalid todo ID")
        if not validate_description(description):
            app_logger.warning(f"Failed to update item: description validation failed for ID {item_id}")
            raise ValueError("Description cannot be empty or contain only whitespace")

        for item in self.items:
            if item.id == item_id:
                old_description = item.description
                item.description = description.strip()
                app_logger.info(f"Updated todo item ID {item.id}: '{old_description}' -> '{item.description}'")
                return item
        app_logger.warning(f"Failed to update item: item with ID {item_id} not found")
        return None

    def complete_item(self, item_id: int) -> bool:
        '''
        Marks item as completed
        '''
        if not validate_todo_id(item_id):
            app_logger.warning(f"Failed to complete item: invalid ID {item_id}")
            return False

        for item in self.items:
            if item.id == item_id:
                if not item.completed:
                    item.completed = True
                    app_logger.info(f"Marked todo item ID {item.id} as complete")
                else:
                    app_logger.info(f"Todo item ID {item.id} was already complete")
                return True
        app_logger.warning(f"Failed to complete item: item with ID {item_id} not found")
        return False

    def delete_item(self, item_id: int) -> bool:
        '''
        Removes item from list
        '''
        if not validate_todo_id(item_id):
            app_logger.warning(f"Failed to delete item: invalid ID {item_id}")
            return False

        for i, item in enumerate(self.items):
            if item.id == item_id:
                del self.items[i]
                app_logger.info(f"Deleted todo item with ID: {item_id}")
                return True
        app_logger.warning(f"Failed to delete item: item with ID {item_id} not found")
        return False

    def get_all_items(self) -> List[TodoItem]:
        '''
        Returns all items in the list
        '''
        app_logger.info(f"Retrieved all todo items ({len(self.items)} total)")
        return self.items.copy()  # Return a copy to prevent external modification