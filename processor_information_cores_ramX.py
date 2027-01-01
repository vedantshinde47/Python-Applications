import platform
import socket
from datetime import datetime

import psutil


def bytes_to_gib(value):
    return value / (1024 ** 3)


def main():
    print("=== PC information ===")
    print("Computer name:", socket.gethostname())
    print("Operating system:", platform.system(), platform.release())
    print("OS version:", platform.version())
    print("Architecture:", platform.architecture()[0])
    print("Python:", platform.python_version())

    print("\n=== Processor ===")
    print("Processor:", platform.processor() or "Not reported by the system")
    print("Physical cores:", psutil.cpu_count(logical=False))
    print("Logical cores:", psutil.cpu_count(logical=True))

    # Current speed, in MHz. Some systems don't report this value.
    cpu_freq = psutil.cpu_freq()
    if cpu_freq:
        print(f"Current reported speed: {cpu_freq.current:.0f} MHz")
        if cpu_freq.max:
            print(f"Maximum reported speed: {cpu_freq.max:.0f} MHz")
    else:
        print("Processor speed: Not reported")

    print(f"CPU usage (brief sample): {psutil.cpu_percent(interval=1)}%")

    print("\n=== Memory ===")
    ram = psutil.virtual_memory()
    print(f"Total RAM:     {bytes_to_gib(ram.total):.2f} GiB")
    print(f"Available RAM: {bytes_to_gib(ram.available):.2f} GiB")
    print(f"Used RAM:      {bytes_to_gib(ram.used):.2f} GiB ({ram.percent}%)")

    print("\n=== Disk space ===")
    # On Windows, list mounted drives; on other systems, check the root.
    if platform.system() == "Windows":
        partitions = psutil.disk_partitions()
    else:
        partitions = [psutil.disk_partitions(all=False)[0]] if psutil.disk_partitions(all=False) else []

    for partition in partitions:
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            print(f"{partition.mountpoint} ({partition.fstype or 'unknown format'})")
            print(f"  Total: {bytes_to_gib(usage.total):.2f} GiB")
            print(f"  Used:  {bytes_to_gib(usage.used):.2f} GiB ({usage.percent}%)")
            print(f"  Free:  {bytes_to_gib(usage.free):.2f} GiB")
        except (PermissionError, OSError):
            print(f"{partition.mountpoint}: unable to read disk information")

    print("\n=== System ===")
    boot_time = datetime.fromtimestamp(psutil.boot_time())
    print("Last boot:", boot_time.strftime("%Y-%m-%d %H:%M:%S"))
    print("Uptime:", datetime.now() - boot_time)

    battery = psutil.sensors_battery()
    if battery:
        status = "plugged in" if battery.power_plugged else "not plugged in"
        print(f"Battery: {battery.percent:.0f}% ({status})")
    else:
        print("Battery: Not detected")

    print("\n=== Network addresses ===")
    for interface, addresses in psutil.net_if_addrs().items():
        ips = [
            address.address
            for address in addresses
            if address.family == socket.AF_INET
        ]
        if ips:
            print(f"{interface}: {', '.join(ips)}")


if __name__ == "__main__":
    main()