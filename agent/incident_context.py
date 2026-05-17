from monitoring.collectors.system_metrics import (
    get_cpu_usage,
    get_memory_usage,
)

from monitoring.collectors.metric_parsers import (
    extract_metric_value
)


def build_incident_context(log):

    cpu_raw = get_cpu_usage()

    memory_raw = get_memory_usage()

    cpu = extract_metric_value(cpu_raw)

    memory = extract_metric_value(memory_raw)

    context = {
        "log": log,
        "cpu_percent": cpu,
        "memory_percent": memory,
    }

    return context
