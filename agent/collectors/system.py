from pathlib import Path
import platform, time, psutil, os

def read_dmi(key):
    path = Path("/sys/class/dmi/id") / key

    try:
        data = path.read_text().strip()
        return data if data else None
    except(FileNotFoundError, PermissionError, OSError):
        return None

def get_dmi_info():
    return {
        "system": {
            "manufacturer" : read_dmi("sys_vendor"),
            "product_name" : read_dmi("product_name"),
            "version" : read_dmi("product_version")
        },
        "bios": {
            "vendor" : read_dmi("bios_vendor"),
            "version" : read_dmi("bios_version"),
            "release_date" : read_dmi("bios_date"),
        },
        "chassis": {
            "vendor" : read_dmi("chassis_vendor"),
            "version" : read_dmi("chassis_version")
        }
    }

def get_kernel_info():
    return {
        "name": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "architecture": platform.machine()
    }

def get_os_info():
    return {
        **{
            key.lower(): value
            for key, value in platform.freedesktop_os_release().items()
        },
        "shell": os.environ.get("SHELL")
    }

def collect_inventory():
    return {
        "hostname": platform.node(),
        "os": get_os_info(), 
        "kernel_info": get_kernel_info(),
        "dmi": get_dmi_info()
    }

def collect_metrics():
    boot_time = psutil.boot_time()
    return {
        "uptime_seconds": int(time.time() - boot_time),
        "boot_time": boot_time
    }