'''
Unit tests for update item functionality
'''

import sys
import os
# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService


def test_update_item_success():
    '''
    Test successfully updating an item's description
    '''
    service = TodoService()
    item = service.add_item("Original description")

    updated_item = service.update_item(item.id, "Updated description")

    assert updated_item is not None
    assert updated_item.description == "Updated description"

    # Verify the change is reflected when retrieving the item again
    retrieved_item = service.get_item(item.id)
    assert retrieved_item.description == "Updated description"


def test_update_nonexistent_item():
    '''
    Test updating an item that doesn't exist
    '''
    service = TodoService()

    result = service.update_item(999, "New description")

    assert result is None


def test_update_item_invalid_description():
    '''
    Test updating an item with an invalid description (empty)
    '''
    service = TodoService()
    item = service.add_item("Original description")

    try:
        service.update_item(item.id, "")
        assert False, "Should have raised ValueError for empty description"
    except ValueError:
        pass  # Expected


def test_update_item_invalid_description_whitespace():
    '''
    Test updating an item with an invalid description (whitespace only)
    '''
    service = TodoService()
    item = service.add_item("Original description")

    try:
        service.update_item(item.id, "   ")
        assert False, "Should have raised ValueError for whitespace-only description"
    except ValueError:
        pass  # Expected


def run_tests():
    test_update_item_success()
    test_update_nonexistent_item()
    test_update_item_invalid_description()
    test_update_item_invalid_description_whitespace()
    print("All update functionality tests passed!")


if __name__ == "__main__":
    run_tests()