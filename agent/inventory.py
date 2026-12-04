from agent.collectors import cpu, disk, memory, network, system

def collect_inventory():
    cpu_info = cpu.collect_inventory()
    disk_info = disk.collect_inventory()
    memory_info = memory.collect_inventory()
    network_info = network.collect_inventory()
    system_info = system.collect_inventory()

    return {
        "hostname": system_info["hostname"],
        "os": system_info["os"],
        "kernel_info": system_info["kernel_info"],
        "dmi": system_info["dmi"],
        "cpu": cpu_info,
        "memory": memory_info,
        "disks": disk_info,
        "network_interfaces": network_info
    }

if __name__ == "__main__":
    import json
    print(json.dumps(collect_inventory(), indent=4))