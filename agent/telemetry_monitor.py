import time

from incident_context import (
    build_incident_context
)

from correlation_engine import (
    detect_root_cause
)

from severity_engine import (
    calculate_severity
)

from monitoring.collectors.system_metrics import (
    get_cpu_usage,
    get_memory_usage,
)

from monitoring.collectors.metric_parsers import (
    extract_metric_value
)


POLL_INTERVAL = 5


def telemetry_monitor():

    while True:

        cpu_raw = get_cpu_usage()

        memory_raw = get_memory_usage()

        cpu = extract_metric_value(cpu_raw)

        memory = extract_metric_value(memory_raw)

        # -------------------------------------
        # Real-time anomaly detection
        # -------------------------------------

        if cpu > 80 or memory > 80:

            log = (
                f"Telemetry Alert: "
                f"CPU={cpu}% "
                f"MEMORY={memory}%"
            )

            context = {
                "log": log,
                "cpu_percent": cpu,
                "memory_percent": memory,
            }

            findings = detect_root_cause(
                context
            )

            severity = calculate_severity(
                context
            )

            incident = {
                "log": log,
                "metrics": context,
                "findings": findings,
                "severity": severity,
            }

            print("\nREAL-TIME INCIDENT DETECTED\n")

            print(incident)

        time.sleep(POLL_INTERVAL)
