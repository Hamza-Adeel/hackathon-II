'''
Unit tests for complete item functionality
'''

import sys
import os
# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService


def test_complete_item_success():
    '''
    Test successfully completing an item
    '''
    service = TodoService()
    item = service.add_item("Test item to complete")

    success = service.complete_item(item.id)

    assert success is True
    completed_item = service.get_item(item.id)
    assert completed_item.completed is True


def test_complete_item_already_completed():
    '''
    Test completing an item that's already completed
    '''
    service = TodoService()
    item = service.add_item("Test item")
    service.complete_item(item.id)  # Complete it once

    # Try to complete it again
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


def run_tests():
    test_complete_item_success()
    test_complete_item_already_completed()
    test_complete_nonexistent_item()
    print("All complete functionality tests passed!")


if __name__ == "__main__":
    run_tests()