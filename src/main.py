from src.models.task import TaskStorage
from src.services.task_service import TaskService
from src.views.cli import CLI

def main():
    storage = TaskStorage()
    service = TaskService(storage)
    cli = CLI(service)

    try:
        while True:
            cli.display_menu()
            choice = cli.get_menu_choice()

            if choice == 1:
                cli.handle_add_task()
            elif choice == 2:
                cli.handle_view_tasks()
            elif choice == 3:
                cli.handle_update_task()
            elif choice == 4:
                cli.handle_delete_task()
            elif choice == 5:
                cli.handle_toggle_status()
            elif choice == 6:
                cli._show_success("Exiting application. Goodbye!")
                break
    except KeyboardInterrupt:
        cli._show_error("\nApplication interrupted by user. Exiting gracefully.")
    except Exception as e:
        cli._show_error(f"An unexpected error occurred: {e}")
        cli._show_error("Exiting application due to unhandled error.")

if __name__ == "__main__":
    main()

