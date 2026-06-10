EMERGENCY_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "heart attack",
    "severe bleeding",
    "stroke",
    "unconscious"
]

def is_emergency(query: str) -> bool:
    query = query.lower()
    return any(keyword in query for keyword in EMERGENCY_KEYWORDS)


if __name__ == "__main__":
    print(is_emergency("I have chest pain"))
    print(is_emergency("What are the symptoms of dengue?"))