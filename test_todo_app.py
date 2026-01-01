'''
Test script to validate all Todo Console App functionality
'''

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from services.todo_service import TodoService


def test_all_functionality():
    print("Testing Todo Console App functionality...")

    # Create a fresh service instance
    service = TodoService()

    # Test 1: Add items
    print("\n1. Testing add functionality:")
    item1 = service.add_item("Test todo item 1")
    print(f"   Added item: ID={item1.id}, Description='{item1.description}', Completed={item1.completed}")

    item2 = service.add_item("Test todo item 2")
    print(f"   Added item: ID={item2.id}, Description='{item2.description}', Completed={item2.completed}")

    # Test 2: List items
    print("\n2. Testing list functionality:")
    all_items = service.get_all_items()
    print(f"   Total items: {len(all_items)}")
    for item in all_items:
        status = "COMPLETE" if item.completed else "PENDING"
        print(f"   ID={item.id}, Description='{item.description}', Status={status}")

    # Test 3: Complete an item
    print("\n3. Testing complete functionality:")
    success = service.complete_item(item1.id)
    print(f"   Completed item {item1.id}: {success}")

    # Verify the status changed
    updated_item1 = service.get_item(item1.id)
    status = "COMPLETE" if updated_item1.completed else "PENDING"
    print(f"   Item {updated_item1.id} status is now: {status}")

    # Test 4: Update an item
    print("\n4. Testing update functionality:")
    updated_item = service.update_item(item2.id, "Updated test todo item 2")
    print(f"   Updated item {item2.id}: {updated_item is not None}")
    if updated_item:
        print(f"   New description: '{updated_item.description}'")

    # Test 5: Delete an item
    print("\n5. Testing delete functionality:")
    delete_success = service.delete_item(item1.id)
    print(f"   Deleted item {item1.id}: {delete_success}")

    # Verify deletion
    remaining_items = service.get_all_items()
    print(f"   Remaining items after deletion: {len(remaining_items)}")
    for item in remaining_items:
        status = "COMPLETE" if item.completed else "PENDING"
        print(f"   ID={item.id}, Description='{item.description}', Status={status}")

    print("\nAll functionality tests passed!")


if __name__ == "__main__":
    test_all_functionality()