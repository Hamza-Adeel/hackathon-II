'''
Contract tests for the list command
'''

import subprocess
import sys
import tempfile


def test_list_command_empty():
    '''
    Test that the list command works with no items
    '''
    # First clear any existing todos by running a new instance
    result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'list'
    ], capture_output=True, text=True)

    # Should succeed with exit code 0
    assert result.returncode == 0
    # Should contain "No todos found" message
    assert "No todos found" in result.stdout


def test_list_command_with_items():
    '''
    Test that the list command works with items present
    '''
    # Add a test item first
    add_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add', 'Test item for list command'
    ], capture_output=True, text=True)

    assert add_result.returncode == 0

    # Now list the items
    list_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'list'
    ], capture_output=True, text=True)

    # Should succeed with exit code 0
    assert list_result.returncode == 0
    # Should contain the added item
    assert "Test item for list command" in list_result.stdout
    assert "PENDING" in list_result.stdout


if __name__ == "__main__":
    test_list_command_empty()
    test_list_command_with_items()
    print("All list command contract tests passed!")