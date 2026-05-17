import requests

PROM_URL = "http://localhost:9090/api/v1/query"


def query_prometheus(query):

    response = requests.get(
        PROM_URL,
        params={"query": query}
    )

    data = response.json()

    return data
