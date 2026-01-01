'''
Unit tests for TodoItem model
'''

import sys
import os
# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.models.todo_item import TodoItem


def test_todo_item_creation():
    '''
    Test creating a TodoItem with valid parameters
    '''
    item = TodoItem(id=1, description="Test description")
    assert item.id == 1
    assert item.description == "Test description"
    assert item.completed == False
    assert item.created_at is not None


def test_todo_item_creation_with_completion_status():
    '''
    Test creating a TodoItem with completed status
    '''
    item = TodoItem(id=1, description="Test description", completed=True)
    assert item.id == 1
    assert item.description == "Test description"
    assert item.completed == True


def test_todo_item_description_validation():
    '''
    Test that TodoItem validates description is not empty
    '''
    try:
        TodoItem(id=1, description="")
        assert False, "Should have raised ValueError for empty description"
    except ValueError:
        pass  # Expected


def test_todo_item_description_validation_whitespace():
    '''
    Test that TodoItem validates description is not whitespace only
    '''
    try:
        TodoItem(id=1, description="   ")
        assert False, "Should have raised ValueError for whitespace-only description"
    except ValueError:
        pass  # Expected


def test_todo_item_description_stripping():
    '''
    Test that TodoItem strips leading/trailing whitespace from description
    '''
    item = TodoItem(id=1, description="  Test description  ")
    assert item.description == "Test description"


def run_tests():
    test_todo_item_creation()
    test_todo_item_creation_with_completion_status()
    test_todo_item_description_validation()
    test_todo_item_description_validation_whitespace()
    test_todo_item_description_stripping()
    print("All TodoItem tests passed!")


if __name__ == "__main__":
    run_tests()