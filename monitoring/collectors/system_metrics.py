from monitoring.collectors.metrics_collector import (
    query_prometheus
)


def get_cpu_usage():

    query = '''
    100 - (
      avg by(instance)(
        rate(node_cpu_seconds_total{mode="idle"}[1m])
      ) * 100
    )
    '''

    return query_prometheus(query)


def get_memory_usage():

    query = '''
    (
      node_memory_MemTotal_bytes
      -
      node_memory_MemAvailable_bytes
    )
    /
    node_memory_MemTotal_bytes * 100
    '''

    return query_prometheus(query)
