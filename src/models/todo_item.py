'''
TodoItem model for the Todo Console App
'''

from datetime import datetime
from dataclasses import dataclass
from typing import Optional


@dataclass
class TodoItem:
    '''
    Represents a single todo item with properties: ID, description, completion status, and creation timestamp
    '''
    id: int
    description: str
    completed: bool = False
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

        # Validate description is not empty or whitespace only
        if not self.description or self.description.strip() == "":
            raise ValueError("Description cannot be empty or contain only whitespace")

        # Ensure description is stripped of leading/trailing whitespace
        self.description = self.description.strip()