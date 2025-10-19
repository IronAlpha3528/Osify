# ...existing code...
import tkinter as tk
from tkinter import filedialog

from pathlib import Path
import datetime
import os
from typing import Optional
from utils.command_runner import run_command
from utils.logging import print_s, print_e


def select_file() -> str:
    """Opens a file dialog to select a file and returns its path."""
    root = tk.Tk()
    root.withdraw()  # Hide the main window

    file_path = filedialog.askopenfilename(
        title="Select a .inf file",
        filetypes=(("IN plain text File", "*.inf"),),
    )

    root.destroy()
    return file_path


def create_backup(backup_dir: Optional[Path | str] = None) -> Optional[Path]:
    """
    Create a timestamped security policy backup (.inf) using secedit (Windows only).

    Parameters:
    - backup_dir: optional path to store the backup. If None, uses utils/Backups.

    Returns:
    - Path to the created backup file on success.
    - None if the OS is unsupported or the backup failed.
    """
    # secedit is Windows-only; return early on non-Windows
    if os.name() != "nt":
        print_e("Backup via secedit is only supported on Windows.")
        return None

    try:
        script_dir = Path(__file__).parent.resolve()
        backup_dir_path = Path(backup_dir) if backup_dir else script_dir / "Backups"
        backup_dir_path.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        backup_file = f"security_policy_backup_{timestamp}.inf"
        backup_filepath = backup_dir_path / backup_file

        backup_command = f'secedit /export /cfg "{str(backup_filepath)}"'
        stdout, return_code = run_command(backup_command)

        if return_code != 0:
            print_e(f"Backup creation failed. Error: {stdout}")
            return None

        print_s(f"Backup file '{backup_filepath}' created successfully.")
        return backup_filepath

    except Exception as e:
        print_e(f"Critical Error: Could not create backup file. Reason: {e}")
        return None
# ...existing code...