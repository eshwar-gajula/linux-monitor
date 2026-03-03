import psutil


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    memory = psutil.virtual_memory()
    return {
        "percent": memory.percent,
        "used": memory.used,
        "total": memory.total,
    }


def get_disk_usage(path="/"):
    disk = psutil.disk_usage(path)
    return {
        "percent": disk.percent,
        "used": disk.used,
        "total": disk.total,
    }


def get_top_processes(limit=5):
    processes = []
    for proc in psutil.process_iter(["pid", "name", "cpu_percent"]):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(key=lambda x: x["cpu_percent"], reverse=True)
    return processes[:limit]