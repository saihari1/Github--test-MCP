def calculate_severity(context):

    cpu = context["cpu_percent"]

    if cpu > 95:
        return "critical"

    if cpu > 80:
        return "high"

    return "medium"
