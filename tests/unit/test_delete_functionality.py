'''
Unit tests for delete item functionality
'''

import sys
import os
# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService


def test_delete_item_success():
    '''
    Test successfully deleting an item
    '''
    service = TodoService()
    item = service.add_item("Test item to delete")

    success = service.delete_item(item.id)

    assert success is True
    assert service.get_item(item.id) is None
    assert len(service.get_all_items()) == 0


def test_delete_nonexistent_item():
    '''
    Test deleting an item that doesn't exist
    '''
    service = TodoService()

    success = service.delete_item(999)

    assert success is False


def test_delete_item_from_multiple():
    '''
    Test deleting one item from a list of multiple items
    '''
    service = TodoService()
    item1 = service.add_item("First item")
    item2 = service.add_item("Second item")
    item3 = service.add_item("Third item")

    # Delete the second item
    success = service.delete_item(item2.id)

    assert success is True
    assert service.get_item(item2.id) is None
    assert len(service.get_all_items()) == 2

    # Verify other items still exist
    assert service.get_item(item1.id) is not None
    assert service.get_item(item3.id) is not None


def run_tests():
    test_delete_item_success()
    test_delete_nonexistent_item()
    test_delete_item_from_multiple()
    print("All delete functionality tests passed!")


if __name__ == "__main__":
    run_tests()