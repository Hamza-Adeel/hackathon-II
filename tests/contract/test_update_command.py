'''
Contract tests for the update command
'''

import subprocess
import sys


def test_update_command_success():
    '''
    Test that the update command works correctly
    '''
    # Add an item first
    add_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add', 'Original description'
    ], capture_output=True, text=True)

    assert add_result.returncode == 0

    # Now update the item
    update_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'update', '1', 'Updated description'
    ], capture_output=True, text=True)

    # Should succeed with exit code 0
    assert update_result.returncode == 0
    # Should contain success message
    assert "Todo ID 1 updated successfully" in update_result.stdout


def test_update_command_nonexistent_item():
    '''
    Test that the update command fails with nonexistent item
    '''
    update_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'update', '999', 'New description'
    ], capture_output=True, text=True)

    # Should fail with exit code != 0
    assert update_result.returncode != 0
    # Should contain error message
    assert "Error: Todo with ID 999 not found" in update_result.stderr


def test_update_command_empty_description():
    '''
    Test that the update command fails with empty description
    '''
    # Add an item first
    add_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add', 'Original description'
    ], capture_output=True, text=True)

    assert add_result.returncode == 0

    # Now try to update with empty description
    update_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'update', '1'
    ], capture_output=True, text=True)

    # Should fail with exit code != 0
    assert update_result.returncode != 0
    # Should contain error message
    assert "Error: New description cannot be empty" in update_result.stderr


if __name__ == "__main__":
    test_update_command_success()
    test_update_command_nonexistent_item()
    test_update_command_empty_description()
    print("All update command contract tests passed!")