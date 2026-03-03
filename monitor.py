import time
import argparse
import signal
import yaml
from datetime import datetime

import metrics
from alerts import AlertManager

running = True


def shutdown_handler(signum, frame):
    global running
    print("\nShutting down monitoring agent gracefully...")
    running = False


signal.signal(signal.SIGINT, shutdown_handler)
signal.signal(signal.SIGTERM, shutdown_handler)


def load_config(config_path):
    with open(config_path, "r") as file:
        return yaml.safe_load(file)


def monitor(config):
    interval = config["monitor"]["interval"]
    thresholds = config["thresholds"]
    consecutive_limit = config["monitor"]["consecutive_breach_limit"]

    alert_manager = AlertManager(
        config["monitor"]["log_file"],
        consecutive_limit
    )

    print("Linux Monitoring Agent Started")

    while running:
        timestamp = datetime.now()

        cpu = metrics.get_cpu_usage()
        memory = metrics.get_memory_usage()
        disk = metrics.get_disk_usage()

        alert_manager.log_info(
            f"\n[{timestamp}] "
            f"CPU: {cpu}% | "
            f"Memory: {memory['percent']}% | "
            f"Disk: {disk['percent']}%"
        )

        alert_manager.check_threshold("CPU", cpu, thresholds["cpu"])
        alert_manager.check_threshold("Memory", memory["percent"], thresholds["memory"])
        alert_manager.check_threshold("Disk", disk["percent"], thresholds["disk"])

        print("Top Processes:")
        for proc in metrics.get_top_processes():
            print(proc)

        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(
        description="Production-Grade Linux System Monitoring Agent"
    )
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    monitor(config)


if __name__ == "__main__":
    main()