from monitoring.collectors.metrics_collector import (
    query_prometheus
)


def get_container_cpu():

    query = '''
    rate(container_cpu_usage_seconds_total[1m])
    '''

    return query_prometheus(query)


def get_container_memory():

    query = '''
    container_memory_usage_bytes
    '''

    return query_prometheus(query)
