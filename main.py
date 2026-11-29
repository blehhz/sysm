from modules import system_info
import json
info = system_info.get_system_info()

# print(json.dumps(info, indent=2))

def print_info(info):

    os = info["os_info"]
    cpu = info["cpu_info"]
    dmi = info["dmi"]
    kernel = info["kernel_info"]
    uptime = info["uptime"]
    memory = info["memory_devices"]
    swap = memory["swap"]
    disks = info["storage_devices"]


    #os info
    print(f"OS: {os["pretty_name"]} {cpu["architecture"]}")
    #host info
    print(f"Host: {dmi["system_info"]["product_name"]} ({dmi["system_info"]["version"]})")

    #kernel info
    print(f"Kernel: {kernel["name"]} {kernel["release"]}")

    #uptime
    print(f"Uptime: d:{uptime["days"]} h:{uptime["hours"]} m:{uptime["minutes"]}")

    #shell
    print(f"Shell: {os["shell"]}")

    #cpu
    print(f"CPU: {cpu["model_name"]} ({cpu["physical_cores"]}) @ {(cpu["frequency"]["max_mhz"] / 1000):.2f}GHz")

    #memory
    print(f"Memory: {(memory["used"] / (1024 ** 3)):.2f} GiB / {(memory["total"] / (1024 ** 3)):.2f} GiB ({(memory["usage_percent"])}%)")

    #swap
    print(f"Swap: {(swap["used"] / (1024 ** 3)):.2f} GiB / {(swap["total"] / (1024 ** 3)):.2f} GiB ({(swap["usage_percent"])}%)")

    #disk

    for disk in disks:
        print(
            f"Disk: ({disk['mountpoint']}) "
            f"{(disk['used'] / (1024 ** 3)):.2f} GiB / "
            f"{(disk['total'] / (1024 ** 3)):.2f} GiB "
            f"({disk['usage_percent']}%)"
            f"({disk['device']}) - "
            f"{disk['filesystem']}"
        )

print_info(info)