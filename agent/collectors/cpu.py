from pathlib import Path
import platform, psutil

def collect_inventory():
    cpu_details = {}
    path = Path("/proc/cpuinfo")

    try:
        content = path.read_text()
        for line in content.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                cpu_details[key.strip()] = value.strip()

            if not line.strip():
                break
    except OSError:
        pass

    return {
        "vendor_id": cpu_details.get("vendor_id"),
        "model_name": cpu_details.get("model name"),
        "cache_size": cpu_details.get("cache size"),
        "architecture": platform.machine(),
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True)
    }

def initialize():
    psutil.cpu_percent(interval=None)


def collect_metrics():
    freq = psutil.cpu_freq()
    return {
        "usage_percent": psutil.cpu_percent(interval=None),
        "frequency": {
            "current_mhz": freq.current if freq else None,
            "min_mhz": freq.min if freq and freq.min > 0 else None,
            "max_mhz": freq.max if freq and freq.max > 0 else None
        }
    }
