import logging


class AlertManager:
    def __init__(self, log_file, consecutive_limit):
        self.consecutive_limit = consecutive_limit
        self.breach_counts = {
            "CPU": 0,
            "Memory": 0,
            "Disk": 0,
        }

        logging.basicConfig(
            filename=log_file,
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(message)s",
        )

    def log_info(self, message):
        print(message)
        logging.info(message)

    def check_threshold(self, metric_name, value, threshold):
        if value > threshold:
            self.breach_counts[metric_name] += 1
        else:
            self.breach_counts[metric_name] = 0

        if self.breach_counts[metric_name] >= self.consecutive_limit:
            alert_msg = (
                f"[ALERT] {metric_name} exceeded threshold "
                f"{self.consecutive_limit} times consecutively: "
                f"{value}% > {threshold}%"
            )
            print(alert_msg)
            logging.warning(alert_msg)
            self.breach_counts[metric_name] = 0