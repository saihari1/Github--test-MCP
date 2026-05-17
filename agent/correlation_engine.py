def detect_root_cause(context):

    findings = []

    cpu = context["cpu_percent"]

    memory = context["memory_percent"]

    log = context["log"]

    if cpu > 85:
        findings.append(
            "High CPU usage detected"
        )

    if memory > 85:
        findings.append(
            "High memory usage detected"
        )

    if "500" in log:
        findings.append(
            "500 errors detected"
        )

    if cpu > 85 and "500" in log:

        findings.append(
            "Possible CPU exhaustion causing failures"
        )

    return findings
