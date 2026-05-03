def detect_intent(query: str):
    query = query.lower()

    if "sales" in query:
        return "sales"

    return "unknown"