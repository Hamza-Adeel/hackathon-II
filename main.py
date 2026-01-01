'''
Interactive Todo Console Application with Menu System
'''

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from services.todo_service import TodoService
from lib.logging import app_logger


class InteractiveTodoApp:
    '''
    Interactive menu-based Todo Console Application
    '''
    def __init__(self):
        self.service = TodoService()
        self.running = True

    def display_menu(self):
        '''
        Display the main menu options
        '''
        print("\n" + "="*50)
        print("TODO CONSOLE APPLICATION")
        print("="*50)
        print("Choose an operation:")
        print("1. Create - Add a new todo item")
        print("2. Read - View all todo items")
        print("3. Update - Update a todo item description")
        print("4. Done - Mark a todo item as complete")
        print("5. Delete - Remove a todo item")
        print("6. Exit - Quit the application")
        print("="*50)

    def get_user_choice(self):
        '''
        Get and validate user menu choice
        '''
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return int(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
                return None
        except KeyboardInterrupt:
            print("\n\nExiting application...")
            return 6
        except Exception as e:
            print(f"Error reading input: {e}")
            return None

    def handle_create(self):
        '''
        Handle creating a new todo item
        '''
        print("\n--- CREATE TODO ---")
        try:
            description = input("Enter todo description: ").strip()
            if not description:
                print("Error: Description cannot be empty")
                return

            todo_item = self.service.add_item(description)
            print(f"✓ Todo added successfully with ID: {todo_item.id}")
        except ValueError as e:
            print(f"Error: {str(e)}")
        except Exception as e:
            print(f"Unexpected error: {str(e)}")

    def handle_read(self):
        '''
        Handle viewing all todo items
        '''
        print("\n--- READ TODO LIST ---")
        items = self.service.get_all_items()
        if not items:
            print("No todos found")
            return

        print("ID | Status    | Description")
        print("---|-----------|-------------------")
        for item in items:
            status = "COMPLETE" if item.completed else "PENDING"
            print(f"{item.id:2} | {status:9} | {item.description}")

    def handle_update(self):
        '''
        Handle updating a todo item description
        '''
        print("\n--- UPDATE TODO ---")
        try:
            # First show current list
            items = self.service.get_all_items()
            if not items:
                print("No todos found to update")
                return

            print("Current todos:")
            print("ID | Status    | Description")
            print("---|-----------|-------------------")
            for item in items:
                status = "COMPLETE" if item.completed else "PENDING"
                print(f"{item.id:2} | {status:9} | {item.description}")

            item_id_input = input("\nEnter ID of the todo to update: ").strip()
            if not item_id_input.isdigit():
                print("Error: ID must be a number")
                return

            item_id = int(item_id_input)
            if item_id <= 0:
                print("Error: ID must be a positive number")
                return

            new_description = input("Enter new description: ").strip()
            if not new_description:
                print("Error: New description cannot be empty")
                return

            item = self.service.update_item(item_id, new_description)
            if item:
                print(f"✓ Todo ID {item_id} updated successfully")
            else:
                print(f"Error: Todo with ID {item_id} not found")
        except ValueError as e:
            print(f"Error: {str(e)}")
        except Exception as e:
            print(f"Unexpected error: {str(e)}")

    def handle_done(self):
        '''
        Handle marking a todo item as complete
        '''
        print("\n--- MARK TODO AS COMPLETE ---")
        try:
            # First show current list
            items = self.service.get_all_items()
            if not items:
                print("No todos found to mark as complete")
                return

            print("Current todos:")
            print("ID | Status    | Description")
            print("---|-----------|-------------------")
            for item in items:
                status = "COMPLETE" if item.completed else "PENDING"
                print(f"{item.id:2} | {status:9} | {item.description}")

            item_id_input = input("\nEnter ID of the todo to mark as complete: ").strip()
            if not item_id_input.isdigit():
                print("Error: ID must be a number")
                return

            item_id = int(item_id_input)
            if item_id <= 0:
                print("Error: ID must be a positive number")
                return

            success = self.service.complete_item(item_id)
            if success:
                print(f"✓ Todo ID {item_id} marked as complete")
            else:
                print(f"Error: Todo with ID {item_id} not found")
        except Exception as e:
            print(f"Unexpected error: {str(e)}")

    def handle_delete(self):
        '''
        Handle deleting a todo item
        '''
        print("\n--- DELETE TODO ---")
        try:
            # First show current list
            items = self.service.get_all_items()
            if not items:
                print("No todos found to delete")
                return

            print("Current todos:")
            print("ID | Status    | Description")
            print("---|-----------|-------------------")
            for item in items:
                status = "COMPLETE" if item.completed else "PENDING"
                print(f"{item.id:2} | {status:9} | {item.description}")

            item_id_input = input("\nEnter ID of the todo to delete: ").strip()
            if not item_id_input.isdigit():
                print("Error: ID must be a number")
                return

            item_id = int(item_id_input)
            if item_id <= 0:
                print("Error: ID must be a positive number")
                return

            success = self.service.delete_item(item_id)
            if success:
                print(f"✓ Todo ID {item_id} deleted successfully")
            else:
                print(f"Error: Todo with ID {item_id} not found")
        except Exception as e:
            print(f"Unexpected error: {str(e)}")

    def run(self):
        '''
        Main application loop
        '''
        print("Welcome to the Interactive Todo Console Application!")
        print("This application allows you to manage your todo items.")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.handle_create()
            elif choice == 2:
                self.handle_read()
            elif choice == 3:
                self.handle_update()
            elif choice == 4:
                self.handle_done()
            elif choice == 5:
                self.handle_delete()
            elif choice == 6:
                print("\nThank you for using the Todo Console Application!")
                print("Goodbye!")
                self.running = False
            else:
                # Invalid choice already handled in get_user_choice
                continue

            # Pause to let user see the result before showing menu again
            if choice and choice != 6:
                input("\nPress Enter to continue...")


def main():
    '''
    Main function to run the interactive application
    '''
    try:
        app = InteractiveTodoApp()
        app.run()
    except Exception as e:
        print(f"Fatal error running application: {e}")
        app_logger.error(f"Fatal error running application: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()