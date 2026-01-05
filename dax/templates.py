def build_dax_query(intent: dict) -> str:
    metric = intent["metric"]
    time_range = intent["time_range"]

    if metric == "revenue" and time_range == "last_7_days":
        return """
        EVALUATE
        ROW(
            "Revenue_Last_7_Days", [Total Revenue Last 7 Days],
            "Revenue_Previous_7_Days", [Total Revenue Previous 7 Days]
        )
        """

    if metric == "revenue" and time_range == "yesterday":
        return """
        EVALUATE
        ROW(
            "Revenue_Yesterday", [Total Revenue Yesterday],
            "Revenue_Day_Before", [Total Revenue Day Before]
        )
        """

    return """
    EVALUATE
    ROW(
        "Revenue", [Total Revenue],
        "Conversion", [Conversion Rate],
        "Churn", [Churn Rate]
    )
    """
