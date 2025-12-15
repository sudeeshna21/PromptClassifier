def classify_task(prompt: str):
    prompt = prompt.lower()

    if any(w in prompt for w in ["proposal", "client", "lead", "sales"]):
        return "Proposal Development"

    if any(w in prompt for w in ["incident", "server", "production", "outage", "error", "bug"]):
        return "Incident Resolution"

    return "Feature Development"
