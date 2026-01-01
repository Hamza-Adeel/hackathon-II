'''
Contract tests for the complete command
'''

import subprocess
import sys


def test_complete_command_success():
    '''
    Test that the complete command works correctly
    '''
    # Add an item first
    add_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add', 'Test item to complete'
    ], capture_output=True, text=True)

    assert add_result.returncode == 0

    # Get the ID from the output (it should be 1)
    # Now complete the item
    complete_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'complete', '1'
    ], capture_output=True, text=True)

    # Should succeed with exit code 0
    assert complete_result.returncode == 0
    # Should contain success message
    assert "Todo ID 1 marked as complete" in complete_result.stdout


def test_complete_command_nonexistent_item():
    '''
    Test that the complete command fails with nonexistent item
    '''
    complete_result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'complete', '999'
    ], capture_output=True, text=True)

    # Should fail with exit code != 0
    assert complete_result.returncode != 0
    # Should contain error message
    assert "Error: Todo with ID 999 not found" in complete_result.stderr


if __name__ == "__main__":
    test_complete_command_success()
    test_complete_command_nonexistent_item()
    print("All complete command contract tests passed!")