'''
Command-line interface handler for the Todo Console App
'''

import argparse
import sys
import os
import importlib.util

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services.todo_service import TodoService


class TodoCLI:
    '''
    Command-line interface handler for the Todo Console App
    '''
    def __init__(self):
        self.service = TodoService()

    def run(self):
        '''
        Main method to run the CLI application
        '''
        parser = argparse.ArgumentParser(description='Todo Console Application')
        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Add command
        add_parser = subparsers.add_parser('add', help='Add a new todo item')
        add_parser.add_argument('description', nargs='*', help='Description of the todo item')

        # List command
        list_parser = subparsers.add_parser('list', help='List all todo items')
        list_parser.add_argument('--all', action='store_true', help='Show all items (default behavior)')

        # View command (alias for list)
        view_parser = subparsers.add_parser('view', help='View all todo items')
        view_parser.add_argument('--all', action='store_true', help='Show all items (default behavior)')

        # Complete command
        complete_parser = subparsers.add_parser('complete', help='Mark a todo item as complete')
        complete_parser.add_argument('id', type=int, help='ID of the todo item to complete')

        # Update command
        update_parser = subparsers.add_parser('update', help='Update a todo item description')
        update_parser.add_argument('id', type=int, help='ID of the todo item to update')
        update_parser.add_argument('new_description', nargs='*', help='New description for the todo item')

        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete a todo item')
        delete_parser.add_argument('id', type=int, help='ID of the todo item to delete')

        # Parse arguments
        args = parser.parse_args()

        # Execute command based on the parsed arguments
        if args.command == 'add':
            self.handle_add(args)
        elif args.command == 'list' or args.command == 'view':
            self.handle_list()
        elif args.command == 'complete':
            self.handle_complete(args)
        elif args.command == 'update':
            self.handle_update(args)
        elif args.command == 'delete':
            self.handle_delete(args)
        else:
            parser.print_help()

    def handle_add(self, args):
        '''
        Handle the add command
        '''
        if not args.description:
            print("Error: Description cannot be empty", file=sys.stderr)
            return

        description = ' '.join(args.description)
        try:
            todo_item = self.service.add_item(description)
            print(f"Todo added successfully with ID: {todo_item.id}")
        except ValueError as e:
            print(f"Error: {str(e)}", file=sys.stderr)

    def handle_list(self):
        '''
        Handle the list/view command
        '''
        items = self.service.get_all_items()
        if not items:
            print("No todos found")
            return

        print("ID | Status    | Description")
        print("---|-----------|-------------------")
        for item in items:
            status = "COMPLETE" if item.completed else "PENDING"
            print(f"{item.id:2} | {status:9} | {item.description}")

    def handle_complete(self, args):
        '''
        Handle the complete command
        '''
        success = self.service.complete_item(args.id)
        if success:
            print(f"Todo ID {args.id} marked as complete")
        else:
            print(f"Error: Todo with ID {args.id} not found", file=sys.stderr)

    def handle_update(self, args):
        '''
        Handle the update command
        '''
        if not args.new_description:
            print(f"Error: New description cannot be empty", file=sys.stderr)
            return

        new_description = ' '.join(args.new_description)
        try:
            item = self.service.update_item(args.id, new_description)
            if item:
                print(f"Todo ID {args.id} updated successfully")
            else:
                print(f"Error: Todo with ID {args.id} not found", file=sys.stderr)
        except ValueError as e:
            print(f"Error: {str(e)}", file=sys.stderr)

    def handle_delete(self, args):
        '''
        Handle the delete command
        '''
        success = self.service.delete_item(args.id)
        if success:
            print(f"Todo ID {args.id} deleted successfully")
        else:
            print(f"Error: Todo with ID {args.id} not found", file=sys.stderr)


def main():
    '''
    Main function to run the application
    '''
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()