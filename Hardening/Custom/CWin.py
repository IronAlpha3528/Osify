# import sys
# import os

# from utils.command_runner import run_command
# from utils.rollback import create_backup

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))


# def create_report():
#     print("Report Generated.")

def apply_custom_hardening(lst):
    print("Sorry,this level is not implemented yet")
    return
#     """Applies a list of security settings."""
#     create_backup()
    
#     # Using enumerate for a cleaner counter
#     for i, setting_no in enumerate(lst, 1):
#         try:
#             # Unpacking the tuple into named variables makes the code easier to read
#             command, description = comm[setting_no]
            
#             print(f"[{i}/{len(lst)}] Attempting to {description}...")
            
#             # Execute the command
#             stdout, return_code = run_command(command)
            
#             # --- CHANGE 2: Use an 'if' statement to check the result ---
#             # Check the return_code to see if the command was successful.
#             if return_code == 0:
#                 print(f"    -> Success: The command completed successfully.")
#             else:
#                 # This handles the error case when the command runs but fails.
#                 print(f"    -> Error: Could not {description}.")
#                 print(f"       Details: {stdout}")

#         # --- CHANGE 3: Catch a specific exception for invalid setting numbers ---
#         except KeyError:
#             print(f"[{i}/{len(lst)}] Error: Setting number '{setting_no}' is not a valid command. Skipping.")
#         # Catch any other unexpected errors during execution
#         except Exception as e:
#             print(f"[{i}/{len(lst)}] An unexpected error occurred for setting '{setting_no}': {e}")

#     create_report()
