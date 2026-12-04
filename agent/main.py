from agent import telemetry, inventory, identity, config

import time
import platform


def advance_schedule(next_run, interval, now):
    next_run += interval

    while next_run <= now:
        next_run += interval

    return next_run


def main():

    print("[sysm] Agent starting...\n")

    try:
        settings = config.load_config()
        config.validate_config(settings)

        agent_id = identity.get_uuid()

    except (OSError, RuntimeError, ValueError, KeyError) as error:
        print(f"[ERROR] Agent initialization failed: {error}")
        return 1

    master_url = settings["master"]["url"]

    telemetry_interval = settings["collection"]["telemetry_interval"]
    inventory_interval = settings["collection"]["inventory_interval"]

    print("[INFO] Configuration loaded successfully")
    print(f"[INFO] Agent ID: {agent_id}")
    print(f"[INFO] Hostname: {platform.node()}")
    print(f"[INFO] Master URL: {master_url}\n")

    telemetry.initialize_cpu()
    print("[INFO] CPU measurement initialized")

    try:
        inventory_data = inventory.collect_inventory()
        print("[INFO] Inventory collected successfully\n")

    except Exception as error:
        inventory_data = None
        print(f"[ERROR] Initial inventory collection failed: {error}\n")

    start_time = time.monotonic()

    next_telemetry = start_time + telemetry_interval
    next_inventory = start_time + inventory_interval

    print("[sysm] Monitoring started")
    print(f"[INFO] Telemetry interval: {telemetry_interval} seconds")
    print(f"[INFO] Inventory interval: {inventory_interval} seconds\n")

    try:

        while True:

            next_run = min(next_telemetry, next_inventory)
            wait_time = next_run - time.monotonic()

            if wait_time > 0:
                time.sleep(wait_time)

            if time.monotonic() >= next_inventory:

                try:
                    inventory_data = inventory.collect_inventory()
                    print("[INFO] Inventory refreshed successfully")

                except Exception as error:
                    print(f"[ERROR] Inventory collection failed: {error}")

                finally:
                    next_inventory = advance_schedule(
                        next_inventory,
                        inventory_interval,
                        time.monotonic()
                    )

            if time.monotonic() >= next_telemetry:

                try:
                    telemetry_data = telemetry.collect_metrics()

                    cpu_usage = telemetry_data["cpu"]["usage_percent"]
                    memory_usage = telemetry_data["memory"]["usage_percent"]

                    print("[INFO] Telemetry collected")
                    print(f"[INFO] CPU: {cpu_usage}%")
                    print(f"[INFO] Memory: {memory_usage}%\n")

                except Exception as error:
                    print(f"[ERROR] Telemetry collection failed: {error}")

                finally:
                    next_telemetry = advance_schedule(
                        next_telemetry,
                        telemetry_interval,
                        time.monotonic()
                    )

    except KeyboardInterrupt:
        print("\n[sysm] Shutting down...")

    print("[sysm] Agent stopped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
