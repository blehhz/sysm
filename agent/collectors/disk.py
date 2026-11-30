import psutil

def collect_inventory():
    devices = []

    for partition in psutil.disk_partitions(all=False):
        devices.append({
            "device": partition.device,
            "mountpoint": partition.mountpoint,
            "filesystem": partition.fstype
        })

    return devices

def collect_metrics():
    devices = []

    for partition in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(partition.mountpoint)

            devices.append({
                "mountpoint": partition.mountpoint,
                "total": usage.total,
                "used": usage.used,
                "free": usage.free,
                "usage_percent": usage.percent
            })
        except OSError:
            continue

    return devices
