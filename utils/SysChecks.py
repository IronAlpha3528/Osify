import platform
import sys
from utils.logging import print_e

def OSDetect():
    plat = platform.platform()
    if "Windows" in plat:
        version = sys.getwindowsversion()
        # Windows 11 build numbers commonly start at 22000
        if version.major == 10 and version.build >= 22000:
            print(f"Windows 11 (Build: {version.build}) system detected.")
            return "Win"
        elif version.major == 10:
            print(f"Windows 10 (Build: {version.build}) system detected.")
            return "Win"
        else:
            print_e(f"Windows {version.major}.{version.minor} (Build: {version.build}) system detected but not supported.")
            print_e("Exiting...")
            return "Win0"
    elif "ubuntu" in plat.lower() or "Ubuntu" in plat:
        try:
            import distro  # type: ignore
            ver_str = distro.version() or "0"
            parts = ver_str.split(".")
            ver_major = int(parts[0]) if parts and parts[0].isdigit() else 0
            ver_minor = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
            ver_f = float(f"{ver_major}.{ver_minor:02d}")
        except Exception:
            ver_f = 0.0
            ver_str = "0"
        print(f"Ubuntu detected (version: {ver_str}).")
        if ver_f >= 20.04:
            return "Ubuntu"
        else:
            print_e("Your OS is not supported yet.")
            print_e("Exiting...")
            return "Ubuntu0"
    elif "centos" in plat.lower() or "centos" in platform.uname().release.lower():
        try:
            import distro  # type: ignore
            ver_str = distro.version() or "0"
            ver_major = int(ver_str.split(".")[0]) if ver_str and ver_str.split(".")[0].isdigit() else 0
        except Exception:
            ver_major = 0
            ver_str = "0"
        print(f"CentOS detected (version: {ver_str}).")
        if ver_major >= 7:
            return "Cent"
        else:
            print_e("Your OS is not supported yet.")
            print_e("Exiting...")
            return "Cent0"
    else:
        print_e("Please use a supported OS.")
        print_e("Exiting...")
        return "0"
    


def AdminCheck():
    import ctypes
    return ctypes.windll.shell32.IsUserAnAdmin()