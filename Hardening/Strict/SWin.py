secedit_settings = {
    # Basic - System Access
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

    # User Account Control
    15: ("[User Account Control]", "Admin Approval Mode for the Built-in Administrator account", "Enabled"),
    16: ("[User Account Control]", "Detect application installations and prompt for elevation", "Enabled"),
    17: ("[User Account Control]", "Run all administrators in Admin Approval Mode", "Enabled"),
    18: ("[User Account Control]", "Switch to the secure desktop when prompting for elevation", "Enabled"),
    48: ("[User Account Control]", "Behaviour of the elevation prompt for standard users", "Automatically deny elevation requests"),
    49: ("[User Account Control]", "Behaviour of the elevation prompt for administrators in Admin Approval Mode", "Prompt for consent on the secure desktop"),

    # Services
    19: ("[Services]", "Remote Registry", "Disabled"),
    20: ("[Services]", "Simple TCP/IP Services (simptcp)", "Disabled"),
    21: ("[Services]", "SNMP Service (SNMP)", "Disabled"),

    # Windows Firewall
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

    # Event Audit
    32: ("[Event Audit]", "Audit Credential Validation", "Success and Failure"),
    33: ("[Event Audit]", "Audit User Account Management", "Success and Failure"),
    34: ("[Event Audit]", "Audit System Integrity", "Success and Failure"),
    35: ("[Event Audit]", "Audit Process Creation", "Success"),
    36: ("[Event Audit]", "Audit Security Group Management", "Success"),
    50: ("[Event Audit]", "Audit Sensitive Privilege Use", "Success and Failure"),
    51: ("[Event Audit]", "Audit Audit Policy Change", "Success"),
    52: ("[Event Audit]", "Audit Other Logon/Logoff Events", "Success and Failure"),

    # Autoplay
    37: ("[Autoplay]", "Turn off Autoplay", "Enabled"),
    38: ("[Autoplay]", "Disallow Autoplay for non-volume devices", "Enabled"),

    # Moderate - Network Security
    39: ("[Network Security]", "Allow Administrator account lockout", "Enabled"),
    40: ("[Network Security]", "Interactive logon: Don't display last signed in", "Enabled"),
    41: ("[Network Security]", "Do not store LAN Manager hash value on next password change", "Enabled"),
    42: ("[Network Security]", "Configure encryption types allowed for Kerberos", "AES128_HMAC_SHA1, AES256_HMAC_SHA1, Future encryption types"),
    43: ("[Network Security]", "Do not allow storage of passwords and credentials for network authentication", "Enabled"),
    44: ("[Network Security]", "Minimum session security for NTLM SSP based (including secure RPC) clients", "Require NTLMv2 session security, Require 128-bit encryption"),
    45: ("[Network Security]", "Allow anonymous SID/Name translation", "Disabled"),
    46: ("[Network Security]", "Do not allow anonymous enumeration of SAM accounts", "Enabled"),
    47: ("[Network Security]", "Do not allow anonymous enumeration of SAM accounts and shares", "Enabled"),

    # Microsoft Defender
    53: ("[Microsoft Defender]", "Allow auditing events in Microsoft Defender Application Guard", "Enabled"),
    54: ("[Microsoft Defender]", "Allow data persistence for Microsoft Defender Application Guard", "Disabled"),
    55: ("[Microsoft Defender]", "Configure Microsoft Defender Application Guard clipboard settings: Clipboard behaviour setting", "Enabled: Enable clipboard operation from an isolated session to the host"),

    # Strict
    56: ("[System Access]", "Access Credential Manager as a trusted caller", "No One"),
    57: ("[System Access]", "Interactive logon: Machine inactivity limit", "900"),
    58: ("[System Access]", "Interactive logon: Message text for users attempting to log on", "Configured"),
    59: ("[System Access]", "Accounts: Rename guest account", "Configured"),
    60: ("[Event Audit]", "Audit File Share", "Success and Failure"),
    61: ("[Event Audit]", "Audit Removable Storage", "Success and Failure"),
    62: ("[Microsoft Defender]", "Allow camera and microphone access in Microsoft Defender Application Guard", "Disabled"),
    63: ("[Microsoft Defender]", "Allow files to download and save to the host operating system from Microsoft Defender Application Guard", "Disabled"),
    64: ("[Autoplay]", "Set the default behaviour for AutoRun", "Enabled: Do not execute any autorun commands")
}

subprocess_settings = {
    # Basic
    65: ("net accounts /minpwlen:12", "Minimum password length set to 12"),
    66: ("net accounts /maxpwage:90", "Maximum password age set to 90"),
    67: ("net accounts /minpwage:1", "Minimum password age set to 1"),

    # Moderate
    68: ("sc config TermService start= disabled", "Remote Desktop Services (TermService) set to Disabled"),
    69: ("sc config RemoteAccess start= disabled", "Routing and Remote Access (RemoteAccess) set to Disabled"),
    70: ("sc config WMSvc start= disabled", "Web Management Service (WMSvc) set to Disabled or Not Installed"),
    71: ("sc config upnphost start= disabled", "UPnP Device Host (upnphost) set to Disabled"),
    72: ("sc config SharedAccess start= disabled", "Internet Connection Sharing (ICS) (SharedAccess) set to Disabled"),

    # Strict
    73: ("sc config BTAGService start= disabled", "Bluetooth Audio Gateway Service (BTAGService) set to Disabled"),
    74: ("sc config bthserv start= disabled", "Bluetooth Support Service (bthserv) set to Disabled"),
    75: ("sc config lfsvc start= disabled", "Geolocation Service (lfsvc) set to Disabled"),
    76: ("sc config WerSvc start= disabled", "Windows Error Reporting Service (WerSvc) set to Disabled"),
    77: ("sc config XboxGipSvc start= disabled", "Xbox Accessory Management Service (XboxGipSvc) set to Disabled"),
    78: ("sc config XblAuthManager start= disabled", "Xbox Live Auth Manager (XblAuthManager) set to Disabled"),
    79: ("sc config XblGameSave start= disabled", "Xbox Live Game Save (XblGameSave) set to Disabled"),
    80: ("sc config XboxNetApiSvc start= disabled", "Xbox Live Networking Service (XboxNetApiSvc) set to Disabled")
}