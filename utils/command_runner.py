import subprocess
import tempfile
import os
from .logging import print_e,print_s

def run_command(command):
    """Executes a shell command and returns its output and exit code."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout.strip(), result.returncode
    except subprocess.CalledProcessError as e:
        # Return error output if available, otherwise stderr
        output = e.stdout.strip() if e.stdout else e.stderr.strip()
        return output, e.returncode

def apply_security_policy(secedit_dict, failed):
    """
    Apply all secedit settings using a temporary .inf file.
    secedit_dict format: { index: (section, setting, value) }
    """
    fd, inf_path = tempfile.mkstemp(suffix=".inf")
    os.close(fd)
    
    try:
        with open(inf_path, 'w', encoding='utf-8') as f:
            current_section = None
            for key in sorted(secedit_dict.keys()):
                section, setting, value = secedit_dict[key]

                # Write section header if it changes
                if section != current_section:
                    current_section = section
                    f.write(f"{current_section}\n")
                
                # Write setting
                f.write(f"{setting} = {value}\n")
        
        print(f"Applying {len(secedit_dict)} secedit settings from temporary INF...")
        cmd = f'secedit /configure /db "C:\\Windows\\security\\local.sdb" /cfg "{inf_path}" /overwrite'
        result, return_code = run_command(cmd)
        if return_code == 0:
            print_s("All secedit settings applied successfully.")
        else:
            print_e(f"Secedit failed: {result}")
            failed.extend(list(secedit_dict.keys()))

    except Exception as e:
        print_e(f"Error applying secedit settings: {e}")
        failed.extend(list(secedit_dict.keys()))
        
    finally:
        if os.path.exists(inf_path):
            os.remove(inf_path)


def apply_subprocess_settings(subprocess_dict, failed):
    """
    Run all commands that can be executed directly.
    """
    total = len(subprocess_dict)
    # Values are expected to be tuples (cmd, desc); iterate values not items
    for idx, (cmd, desc) in enumerate(subprocess_dict.values(), start=1):
        print(f"[{idx}/{total}] Running: {desc}")
        result, return_code = run_command(cmd)
        if return_code == 0:
            print_s(f"Success: {result}")
        else:
            print_e(f"Failed: {desc}\nDetails: {result}")
            failed.append(desc)