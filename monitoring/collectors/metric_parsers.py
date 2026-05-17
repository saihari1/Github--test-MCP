def extract_metric_value(metric_response):

    try:

        value = metric_response[
            "data"
        ]["result"][0]["value"][1]

        return float(value)

    except Exception:

        return 0
