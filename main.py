import sys
from monitor import start_monitoring
from graph import show_graphs
from logger import clear_logs

def display_menu():
    print("\n" + "="*30)
    print("   System Resource Monitor")
    print("="*30)
    print("1. Start monitoring")
    print("2. Show graphs")
    print("3. Clear logs")
    print("4. Exit")
    print("==============================")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            start_monitoring()
        elif choice == '2':
            show_graphs()
        elif choice == '3':
            clear_logs()
        elif choice == '4':
            print("Exiting program. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
