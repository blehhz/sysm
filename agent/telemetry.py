from agent.collectors import cpu, disk, memory, network, system
from datetime import datetime, timezone

def initialize_cpu():
    cpu.initialize()

def collect_metrics():
    cpu_info = cpu.collect_metrics()
    disk_info = disk.collect_metrics()
    memory_info = memory.collect_metrics()
    network_info = network.collect_metrics()
    uptime_info = system.collect_metrics()

    return {
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "uptime_info": uptime_info,
        "cpu": cpu_info,
        "memory": memory_info,
        "disks": disk_info,
        "network_interfaces": network_info
    }

if __name__ == "__main__":
    import json
    print(json.dumps(collect_metrics(), indent=4))