import socket, psutil

def collect_inventory():
    interfaces = []

    addresses = psutil.net_if_addrs()
    interface_stats = psutil.net_if_stats()

    for interface, addrs in addresses.items():
        ipv4 = []
        ipv6 = []
        mac_address = None

        for addr in addrs:
            if addr.family == socket.AF_INET:
                ipv4.append({
                    "address": addr.address,
                    "netmask": addr.netmask,
                    "broadcast": addr.broadcast
                })

            elif addr.family == socket.AF_INET6:
                ipv6.append({
                    "address": addr.address,
                    "netmask": addr.netmask
                })

            elif addr.family == psutil.AF_LINK:
                mac_address = addr.address

        stats = interface_stats.get(interface)

        interfaces.append({
            "interface": interface,
            "mac": mac_address,
            "ipv4": ipv4,
            "ipv6": ipv6,
            "mtu": stats.mtu if stats else None,
            "speed": stats.speed if stats else None
        })

    return interfaces

def collect_metrics():
    interfaces = []

    addresses = psutil.net_if_addrs()
    interface_stats = psutil.net_if_stats()
    network_io = psutil.net_io_counters(pernic=True)

    for interface, _ in addresses.items():
        stats = interface_stats.get(interface)
        io = network_io.get(interface)

        interfaces.append({
            "interface": interface,
            "status": stats.isup if stats else None,
            "bytes_sent": io.bytes_sent if io else None,
            "bytes_received": io.bytes_recv if io else None,
            "packets_sent": io.packets_sent if io else None,
            "packets_received": io.packets_recv if io else None,
            "errors_in": io.errin if io else None,
            "errors_out": io.errout if io else None,
            "drops_in": io.dropin if io else None,
            "drops_out": io.dropout if io else None
        })

    return interfaces