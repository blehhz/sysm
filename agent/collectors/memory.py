import psutil

def collect_inventory():
    ram = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return {
        "total_ram": ram.total,
        "total_swap": swap.total
    }

def collect_metrics():
    ram = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return {
        "used": ram.used,
        "available": ram.available,
        "free": ram.free,
        "usage_percent": ram.percent,
        "swap": {
            "used": swap.used,
            "free": swap.free,
            "usage_percent": swap.percent
        }
    }