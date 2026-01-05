def parse_intent(user_query: str) -> dict:
    q = user_query.lower()

    if "yesterday" in q:
        time_range = "yesterday"
    elif "last week" in q:
        time_range = "last_7_days"
    else:
        time_range = "today"

    if "revenue" in q:
        metric = "revenue"
    elif "conversion" in q:
        metric = "conversion"
    else:
        metric = "overview"

    return {
        "metric": metric,
        "time_range": time_range
    }
