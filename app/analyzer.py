
def identify_topic(text):
    value = text.lower()
    if any(x in value for x in ("bgp", "neighbor", "neighbour", "peer")):
        return "BGP neighbour"
    if any(x in value for x in ("interface", "port", "link", "physical")):
        return "Interface"
    if any(x in value for x in ("unreachable", "cannot reach", "not reachable", "ping fails")):
        return "Device reachability"
    return "General network incident"

def build_fallback_analysis(incident, evidence, retrieved):
    topic = identify_topic(incident + " " + evidence)
    if not retrieved:
        return {
            "summary": "The incident could not be matched confidently to the available sample runbooks.",
            "possible_causes": ["The issue may be outside the topics covered by this knowledge base.",
                                "More incident details or diagnostic evidence may be needed."],
            "checks": ["Confirm the device, interface, protocol, and time of the incident.",
                       "Collect approved read-only status output and compare it with an approved runbook."],
            "next_step": "Provide more evidence or add a relevant approved runbook.",
            "caution": "No root cause has been confirmed."
        }

    text = "\\n".join(d["content"] for d in retrieved)
    checks = []
    for line in text.splitlines():
        item = line.strip().lstrip("-* ").strip()
        if item.lower().startswith(("check ", "verify ", "review ", "confirm ", "compare ")):
            if item not in checks:
                checks.append(item)
    if not checks:
        checks = ["Confirm the symptom using approved read-only device output.",
                  "Compare observed state with the retrieved runbook guidance."]
    return {
        "summary": f"The incident appears related to {topic}. Retrieved runbook material is guidance, not proof of a root cause.",
        "possible_causes": ["A physical or logical connectivity issue may contribute.",
                            "A peer, routing, addressing, or configuration condition may need verification.",
                            "The available evidence may not be sufficient to isolate the cause."],
        "checks": checks[:6],
        "next_step": "Perform relevant read-only checks, record actual outputs, and reassess which hypothesis is supported.",
        "caution": "These are preliminary hypotheses. Validate command syntax and procedures for the exact platform and release. Do not make changes based only on this assistant."
    }
