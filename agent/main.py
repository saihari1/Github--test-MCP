# Updated `agent/main.py`

import hashlib
import threading
import time
import traceback

from agent.collector import stream_logs

from agent.analyzer import (
    analyze_log
)

from agent.decision_engine import (
    should_alert
)

from agent.incident_reporter import (
    generate_incident_report
)

from agent.mailer import send_email

from agent.incident_context import (
    build_incident_context
)

from agent.correlation_engine import (
    detect_root_cause
)

from agent.severity_engine import (
    calculate_severity
)

from monitoring.collectors.system_metrics import (
    get_cpu_usage,
    get_memory_usage,
)

from monitoring.collectors.metric_parsers import (
    extract_metric_value
)


ALERT_CACHE = {}

ALERT_COOLDOWN_SECONDS = 300

POLL_INTERVAL = 5


# =========================================================
# Incident Deduplication
# =========================================================


def generate_incident_key(analysis):

    unique_string = (
        f"{analysis.get('severity')}-"
        f"{analysis.get('issue')}-"
        f"{analysis.get('root_cause')}"
    )

    return hashlib.md5(
        unique_string.encode()
    ).hexdigest()



def is_duplicate_alert(incident_key):

    current_time = time.time()

    if incident_key in ALERT_CACHE:

        last_alert_time = ALERT_CACHE[
            incident_key
        ]

        if (
            current_time - last_alert_time
            < ALERT_COOLDOWN_SECONDS
        ):
            return True

    ALERT_CACHE[incident_key] = current_time

    return False


# =========================================================
# Unified Incident Processing Pipeline
# =========================================================


def process_incident(log):

    print("\n================================================")
    print("NEW TELEMETRY EVENT")
    print("================================================\n")

    print(log)

    # ------------------------------------------------
    # Build observability context
    # ------------------------------------------------

    context = build_incident_context(log)

    print(
        "\n================ METRICS CONTEXT ================\n"
    )

    print(context)

    # ------------------------------------------------
    # Detect metric + log correlations
    # ------------------------------------------------

    findings = detect_root_cause(
        context
    )

    # ------------------------------------------------
    # Calculate severity
    # ------------------------------------------------

    calculated_severity = (
        calculate_severity(context)
    )

    # ------------------------------------------------
    # Build enriched incident payload
    # ------------------------------------------------

    incident_data = {
        "log": log,
        "metrics": context,
        "findings": findings,
        "severity": calculated_severity,
    }

    print(
        "\n================ INCIDENT DATA ================\n"
    )

    print(incident_data)

    # ------------------------------------------------
    # AI analysis
    # ------------------------------------------------

    analysis = analyze_log(
        incident_data
    )

    print("\n================================================")
    print("AI ANALYSIS")
    print("================================================\n")

    print(analysis)

    if not should_alert(analysis):
        return

    # ------------------------------------------------
    # Generate report
    # ------------------------------------------------

    report = generate_incident_report(
        analysis
    )

    print("\n================================================")
    print("INCIDENT REPORT")
    print("================================================\n")

    print(report)

    # ------------------------------------------------
    # Deduplication
    # ------------------------------------------------

    incident_key = generate_incident_key(
        analysis
    )

    if is_duplicate_alert(incident_key):

        print(
            "\nDUPLICATE ALERT DETECTED — "
            "EMAIL SUPPRESSED\n"
        )

        return

    # ------------------------------------------------
    # Send email alert
    # ------------------------------------------------

    send_email(
        subject=(
            f"[{analysis.get('severity').upper()}] "
            f"Incident Detected"
        ),
        body=report,
    )

    print("\nEMAIL ALERT SENT\n")


# =========================================================
# Real-Time Telemetry Monitoring
# =========================================================


def telemetry_monitor():

    while True:

        try:

            cpu_raw = get_cpu_usage()

            memory_raw = get_memory_usage()

            cpu_percent = extract_metric_value(
                cpu_raw
            )

            memory_percent = extract_metric_value(
                memory_raw
            )

            print(
                f"\nLIVE METRICS => "
                f"CPU: {cpu_percent}% | "
                f"MEMORY: {memory_percent}%\n"
            )

            # ----------------------------------------
            # Real-time anomaly detection
            # ----------------------------------------

            if (
                cpu_percent > 70
                or memory_percent > 70
            ):

                telemetry_log = (
                    f"Telemetry Alert | "
                    f"CPU={cpu_percent}% | "
                    f"MEMORY={memory_percent}%"
                )

                process_incident(
                    telemetry_log
                )

        except Exception as e:

            print(
                f"\nTelemetry monitor error: {e}\n"
            )

            traceback.print_exc()

        time.sleep(POLL_INTERVAL)


# =========================================================
# Log Monitoring
# =========================================================


def log_monitor():

    print("\nLog monitor started...\n")

    while True:

        try:

            logs_found = False

            for log in stream_logs():

                logs_found = True

                process_incident(log)

            if not logs_found:

                print(
                    "\nNo new logs detected...\n"
                )

        except Exception as e:

            print(
                f"\nLog monitor error: {e}\n"
            )

            traceback.print_exc()

        time.sleep(POLL_INTERVAL)


# =========================================================
# Main Entry
# =========================================================


def main():

    print(
        "\nAI Incident Response Agent Started...\n"
    )

    # ----------------------------------------
    # Start telemetry monitor thread
    # ----------------------------------------

    telemetry_thread = threading.Thread(
        target=telemetry_monitor,
        daemon=True,
    )

    telemetry_thread.start()

    # ----------------------------------------
    # Start log monitoring
    # ----------------------------------------

    log_monitor()


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nAgent stopped manually.\n")

    except Exception as e:

        print(f"\nFatal agent error: {e}\n")

        traceback.print_exc()
