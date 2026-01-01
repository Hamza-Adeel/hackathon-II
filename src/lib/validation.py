'''
Validation utilities for the Todo Console App
'''

def validate_description(description: str) -> bool:
    '''
    Validates that a description is not empty or whitespace only
    '''
    if not description or description.strip() == "":
        return False
    return True


def validate_todo_id(todo_id: int) -> bool:
    '''
    Validates that a todo ID is a positive integer
    '''
    if not isinstance(todo_id, int) or todo_id <= 0:
        return False
    return True