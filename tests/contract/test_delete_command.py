'''
Contract tests for the delete command
'''

import subprocess
import sys


def test_delete_command_success():
    '''
    Test that the delete command works correctly
    '''
    # Add an item first
    add_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add', 'Test item to delete'
    ], capture_output=True, text=True)

    assert add_result.returncode == 0

    # Now delete the item
    delete_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'delete', '1'
    ], capture_output=True, text=True)

    # Should succeed with exit code 0
    assert delete_result.returncode == 0
    # Should contain success message
    assert "Todo ID 1 deleted successfully" in delete_result.stdout


def test_delete_command_nonexistent_item():
    '''
    Test that the delete command fails with nonexistent item
    '''
    delete_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'delete', '999'
    ], capture_output=True, text=True)

    # Should fail with exit code != 0
    assert delete_result.returncode != 0
    # Should contain error message
    assert "Error: Todo with ID 999 not found" in delete_result.stderr


if __name__ == "__main__":
    test_delete_command_success()
    test_delete_command_nonexistent_item()
    print("All delete command contract tests passed!")