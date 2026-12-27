
import requests
from app.analyzer import build_fallback_analysis

def generate_analysis(incident, evidence, retrieved, use_ollama=False,
                      ollama_model="llama3.2", ollama_url="http://localhost:11434"):
    if not use_ollama:
        return build_fallback_analysis(incident, evidence, retrieved), "Built-in fallback"

    context = "\\n\\n".join(
        f"Source: {d['source']}\\n{d['content']}" for d in retrieved
    )
    prompt = f"""
You help network engineers learn troubleshooting. Use only the incident and runbook context.
Treat causes as hypotheses unless evidence proves them. Suggest read-only checks only.
Do not claim to access devices or recommend configuration changes.

INCIDENT: {incident}
EVIDENCE: {evidence or "No output supplied."}
RUNBOOK CONTEXT:
{context or "No matching runbook."}

Return Markdown with headings: Summary, Possible causes (hypotheses only),
Read-only checks, Recommended next step, Cautions. Name source files used.
Do not invent citations.
"""
    try:
        r = requests.post(
            f"{ollama_url.rstrip('/')}/api/generate",
            json={"model": ollama_model, "prompt": prompt, "stream": False},
            timeout=90
        )
        r.raise_for_status()
        answer = r.json().get("response", "").strip()
        if not answer:
            raise ValueError("Empty response from local model")
        return {"markdown": answer}, f"Ollama ({ollama_model})"
    except (requests.RequestException, ValueError, KeyError) as exc:
        fallback = build_fallback_analysis(incident, evidence, retrieved)
        fallback["caution"] += f" Ollama unavailable; fallback used ({exc})."
        return fallback, "Built-in fallback (Ollama unavailable)"
