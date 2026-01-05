import requests

POWERBI_DATASET_ID = "DATASET_ID"
POWERBI_API_URL = f"https://api.powerbi.com/v1.0/myorg/datasets/{POWERBI_DATASET_ID}/executeQueries"

def run_dax_query(dax_query: str):
    headers = {
        "Authorization": "Bearer MOCK_TOKEN",
        "Content-Type": "application/json"
    }

    body = {
        "queries": [
            {"query": dax_query}
        ],
        "serializerSettings": {
            "includeNulls": True
        }
    }

    response = requests.post(POWERBI_API_URL, headers=headers, json=body)
    return response.json()
