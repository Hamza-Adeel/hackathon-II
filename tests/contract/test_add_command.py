'''
Contract tests for the add command
'''

import subprocess
import sys
import os
import tempfile
import pytest


def test_add_command_success():
    '''
    Test that the add command works correctly
    '''
    # Test adding a simple todo item
    result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add', 'Test todo description'
    ], capture_output=True, text=True)

    # Should succeed with exit code 0
    assert result.returncode == 0
    # Should contain success message
    assert "Todo added successfully with ID:" in result.stdout


def test_add_command_empty_description():
    '''
    Test that the add command fails with empty description
    '''
    result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add'
    ], capture_output=True, text=True)

    # Should fail with exit code != 0
    assert result.returncode != 0
    # Should contain error message
    assert "Error:" in result.stderr


def test_add_command_whitespace_description():
    '''
    Test that the add command fails with whitespace-only description
    '''
    result = subprocess.run([
        sys.executable, 'src/cli/todo_cli.py', 'add', '   '
    ], capture_output=True, text=True)

    # Should fail with exit code != 0
    assert result.returncode != 0
    # Should contain error message
    assert "Error:" in result.stderr


if __name__ == "__main__":
    test_add_command_success()
    test_add_command_empty_description()
    test_add_command_whitespace_description()
    print("All add command contract tests passed!")