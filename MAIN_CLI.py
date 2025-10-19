# THIS IS THE MAIN FILE FOR THE CLI OPTION

import sys
from utils.SysChecks import OSDetect, AdminCheck
from utils.rollback import create_backup
from utils.logging import print_e

# --- Import Hardening Modules ---
# Each of these modules contains the main function for its hardening level.
OS = OSDetect()

if(OS[-1] == "0"):
    exit(0)

elif OS == "Win":
    from Hardening.Basic.BWin import apply_basic_hardening
    from Hardening.Moderate.MWin import apply_moderate_hardening
    from Hardening.Strict.SWin import apply_strict_hardening
    from Hardening.Custom.CWin import apply_custom_hardening
    
elif OS == "Ubuntu":
    from Hardening.Basic.BUbun import apply_basic_hardening
    from Hardening.Moderate.MUbun import apply_moderate_hardening
    from Hardening.Strict.SUbun import apply_strict_hardening
    from Hardening.Custom.CUbun import apply_custom_hardening

elif OS == "CentOS":
    from Hardening.Basic.BCent import apply_basic_hardening
    from Hardening.Moderate.MCent import apply_moderate_hardening
    from Hardening.Strict.SCent import apply_strict_hardening
    from Hardening.Custom.CCent import apply_custom_hardening

else:
    print_e("Error in detecting OS")


def display_menu():
    """Displays the main menu to the user."""
    if not AdminCheck():
        print("Please give Administrator Access before running the program")
        exit(0)
    print("Osify")
    page = int(input("What do you want to do?\n 1. System Hardening\n 2. Rollback\n 3. Logs\n 4. Reports\n 5. Settings\n 6. Exit\n Select your choice[1-6]:"))
    match page:
        case 1:
            print("Please select a hardening level to apply:")
            print("  1. Basic")
            print("  2. Moderate")
            print("  3. Strict")
            print("  4. Custom")
            print("  5. Exit")
            return input("Enter your choice [1-5]: ")
        case 2:
            pass

        case 3:
            pass

        case 4:
            pass
        
        case 5:
            pass
        
        case 6:
            print("Exiting the application....")
            exit(0)

def main():
    # 1. Perform initial safety checks
    if not AdminCheck():
        print("This script requires administrator privileges.")
        sys.exit(0)

    # 2. Main application loop
    while True:
        choice = display_menu()
        if choice == '1':
            apply_basic_hardening()
            main()
            break
        elif choice == '2':
            # apply_moderate_hardening()
            # main()
            break
        elif choice == '3':
            # apply_strict_hardening()
            # main()
            break
        elif choice == '4':
            # apply_custom_hardening()
            # main()
            break

def CLI():
    main()