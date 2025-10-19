import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from utils.rollback import create_backup
from utils.logging import print_s,print_e
from utils.command_runner import apply_security_policy,apply_subprocess_settings
from utils.report import report

secedit_settings = {
    # Basic
    1: ("[System Access]", "Store passwords using reversible encryption", "Disabled"),
    2: ("[System Access]", "Password must meet complexity requirements", "Enabled"),
    3: ("[System Access]", "Enforce password history", "24"),
    4: ("[System Access]", "Account lockout duration", "15"),
    5: ("[System Access]", "Account lockout threshold", "5"),
    6: ("[System Access]", "Allow log on locally", "Administrators, Users"),
    7: ("[System Access]", "Accounts: Guest account status", "Disabled"),
    8: ("[System Access]", "Access this computer from the network", "Administrators, Remote Desktop Users"),
    9: ("[System Access]", "Accounts: Block Microsoft accounts", "Users can't add or log on with Microsoft accounts"),
    10: ("[System Access]", "Accounts: Limit local account use of blank passwords to console logon only", "Enabled"),
    11: ("[System Access]", "Configure 'Accounts: Rename administrator account'", "CustomName"),
    12: ("[System Access]", "Interactive logon: Do not require CTRL+ALT+DEL", "Disabled"),
    13: ("[System Access]", "Interactive logon: Prompt user to change password before expiration", "14"),
    14: ("[System Access]", "Network access: Let Everyone permissions apply to anonymous users", "Disabled"),

    15: ("[User Account Control]", "Admin Approval Mode for the Built-in Administrator account", "Enabled"),
    16: ("[User Account Control]", "Detect application installations and prompt for elevation", "Enabled"),
    17: ("[User Account Control]", "Run all administrators in Admin Approval Mode", "Enabled"),
    18: ("[User Account Control]", "Switch to the secure desktop when prompting for elevation", "Enabled"),

    19: ("[Services]", "Remote Registry", "Disabled"),
    20: ("[Services]", "Simple TCP/IP Services (simptcp)", "Disabled"),
    21: ("[Services]", "SNMP Service (SNMP)", "Disabled"),

    22: ("[Windows Firewall]", "Private: Firewall state", "On"),
    23: ("[Windows Firewall]", "Private: Inbound connections", "Block"),
    24: ("[Windows Firewall]", "Private: Outbound connections", "Allow"),
    25: ("[Windows Firewall]", "Private: Logging: Log dropped packets", "Yes"),
    26: ("[Windows Firewall]", "Private: Logging: Log successful connections", "Yes"),
    27: ("[Windows Firewall]", "Public: Firewall state", "On"),
    28: ("[Windows Firewall]", "Public: Inbound connections", "Block"),
    29: ("[Windows Firewall]", "Public: Outbound connections", "Allow"),
    30: ("[Windows Firewall]", "Public: Logging: Log dropped packets", "Yes"),
    31: ("[Windows Firewall]", "Public: Logging: Log successful connections", "Yes"),

    32: ("[Event Audit]", "Audit Credential Validation", "Success and Failure"),
    33: ("[Event Audit]", "Audit User Account Management", "Success and Failure"),
    34: ("[Event Audit]", "Audit System Integrity", "Success and Failure"),
    35: ("[Event Audit]", "Audit Process Creation", "Success"),
    36: ("[Event Audit]", "Audit Security Group Management", "Success"),

    37: ("[Autoplay]", "Turn off Autoplay", "Enabled"),
    38: ("[Autoplay]", "Disallow Autoplay for non-volume devices", "Enabled"),

}

subprocess_settings = {
    39: ("net accounts /minpwlen:12", "Minimum password length set to 12"),
    40: ("net accounts /maxpwage:90", "Maximum password age set to 90"),
    41: ("net accounts /minpwage:1", "Minimum password age set to 1"),
}

def apply_basic_hardening():

    backup_file = create_backup()
    failed = []

    apply_security_policy(secedit_settings,failed)

    apply_subprocess_settings(subprocess_settings,failed)
    print_s(f"Basic Hardening Applied with [{len(failed)}/{len(secedit_settings)}] errors")
    report(secedit_settings,subprocess_settings,failed)