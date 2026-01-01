'''
Unit tests for TodoService
'''

import sys
import os
# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService
from src.models.todo_item import TodoItem


def test_add_item():
    '''
    Test adding an item to the service
    '''
    service = TodoService()
    item = service.add_item("Test description")

    assert item.id == 1
    assert item.description == "Test description"
    assert item.completed == False
    assert len(service.get_all_items()) == 1


def test_get_all_items():
    '''
    Test getting all items from the service
    '''
    service = TodoService()
    service.add_item("First item")
    service.add_item("Second item")

    items = service.get_all_items()
    assert len(items) == 2
    assert items[0].description == "First item"
    assert items[1].description == "Second item"

    # Verify it returns a copy (modifying the copy doesn't affect the original)
    items_copy = service.get_all_items()
    items_copy.clear()
    assert len(service.get_all_items()) == 2  # Original should be unchanged


def test_get_item_by_id():
    '''
    Test getting a specific item by ID
    '''
    service = TodoService()
    added_item = service.add_item("Test item")
    retrieved_item = service.get_item(added_item.id)

    assert retrieved_item is not None
    assert retrieved_item.id == added_item.id
    assert retrieved_item.description == "Test item"


def test_get_nonexistent_item():
    '''
    Test getting an item that doesn't exist
    '''
    service = TodoService()
    item = service.get_item(999)

    assert item is None


def test_update_item():
    '''
    Test updating an item's description
    '''
    service = TodoService()
    original_item = service.add_item("Original description")

    updated_item = service.update_item(original_item.id, "Updated description")

    assert updated_item is not None
    assert updated_item.description == "Updated description"

    # Verify the item in the service was actually updated
    retrieved_item = service.get_item(original_item.id)
    assert retrieved_item.description == "Updated description"


def test_update_nonexistent_item():
    '''
    Test updating an item that doesn't exist
    '''
    service = TodoService()
    result = service.update_item(999, "New description")

    assert result is None


def test_complete_item():
    '''
    Test completing an item
    '''
    service = TodoService()
    item = service.add_item("Test item")

    success = service.complete_item(item.id)

    assert success is True
    completed_item = service.get_item(item.id)
    assert completed_item.completed is True


def test_complete_nonexistent_item():
    '''
    Test completing an item that doesn't exist
    '''
    service = TodoService()
    success = service.complete_item(999)

    assert success is False


def test_delete_item():
    '''
    Test deleting an item
    '''
    service = TodoService()
    item = service.add_item("Test item")

    success = service.delete_item(item.id)

    assert success is True
    assert len(service.get_all_items()) == 0
    assert service.get_item(item.id) is None


def test_delete_nonexistent_item():
    '''
    Test deleting an item that doesn't exist
    '''
    service = TodoService()
    success = service.delete_item(999)

    assert success is False


def run_tests():
    test_add_item()
    test_get_all_items()
    test_get_item_by_id()
    test_get_nonexistent_item()
    test_update_item()
    test_update_nonexistent_item()
    test_complete_item()
    test_complete_nonexistent_item()
    test_delete_item()
    test_delete_nonexistent_item()
    print("All TodoService tests passed!")


if __name__ == "__main__":
    run_tests()