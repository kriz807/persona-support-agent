def detect_persona(query):
    query = query.lower()

    if any(word in query for word in [
        "angry",
        "frustrated",
        "annoyed",
        "terrible",
        "fed up"
    ]):
        return "Frustrated User"

    elif any(word in query for word in [
        "api",
        "sdk",
        "integration",
        "token",
        "authentication",
        "code"
    ]):
        return "Technical Expert"

    else:
        return "Business Executive"