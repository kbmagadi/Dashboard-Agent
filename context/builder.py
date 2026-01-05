def build_context(powerbi_response: dict) -> dict:
    rows = powerbi_response["results"][0]["tables"][0]["rows"]

    return {
        "metrics": rows[0]
    }
