from main_menu import MainMenu

try:
    while True:
        MainMenu.show_menu()
except Exception as e:
    print(f"Error occurred during execution of exepense-tracker: {e}")