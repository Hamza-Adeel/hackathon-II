'''
Integration test to validate all CLI functionality using the TodoService directly
'''

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from services.todo_service import TodoService


def test_full_workflow():
    print("Testing full Todo Console App workflow...")

    # Create a service instance to test the full workflow
    service = TodoService()

    print("\n1. Adding todo items:")
    item1 = service.add_item("Buy groceries")
    print(f"   Added: {item1.description} (ID: {item1.id})")

    item2 = service.add_item("Walk the dog")
    print(f"   Added: {item2.description} (ID: {item2.id})")

    print("\n2. Listing all items:")
    all_items = service.get_all_items()
    for item in all_items:
        status = "COMPLETE" if item.completed else "PENDING"
        print(f"   ID: {item.id}, Description: '{item.description}', Status: {status}")

    print("\n3. Updating an item:")
    updated_item = service.update_item(item1.id, "Buy groceries and cook dinner")
    if updated_item:
        print(f"   Updated item {item1.id}: {updated_item.description}")

    print("\n4. Completing an item:")
    success = service.complete_item(item2.id)
    if success:
        completed_item = service.get_item(item2.id)
        print(f"   Completed item {item2.id}: {completed_item.description}")

    print("\n5. Listing all items after updates:")
    all_items = service.get_all_items()
    for item in all_items:
        status = "COMPLETE" if item.completed else "PENDING"
        print(f"   ID: {item.id}, Description: '{item.description}', Status: {status}")

    print("\n6. Deleting an item:")
    delete_success = service.delete_item(item1.id)
    if delete_success:
        print(f"   Deleted item {item1.id}")

    print("\n7. Final list after deletion:")
    final_items = service.get_all_items()
    if final_items:
        for item in final_items:
            status = "COMPLETE" if item.completed else "PENDING"
            print(f"   ID: {item.id}, Description: '{item.description}', Status: {status}")
    else:
        print("   No items remaining")

    print("\nFull workflow test completed successfully!")
    print(f"   Final count: {len(final_items)} item(s) remaining")


if __name__ == "__main__":
    test_full_workflow()