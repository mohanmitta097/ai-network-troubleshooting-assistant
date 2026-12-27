# AI-Powered Network Troubleshooting Assistant

A beginner-friendly educational prototype that accepts a network incident, retrieves relevant synthetic runbook guidance with TF-IDF, and produces structured troubleshooting suggestions.

**Safety:** This application does not connect to routers, execute commands, or make configuration changes. Use synthetic or sanitised data only. Validate all suggestions against official vendor documentation and approved procedures.

## Features
- Streamlit web interface
- Runbook retrieval using scikit-learn TF-IDF
- BGP neighbour, interface-down, and device-unreachable sample runbooks
- Transparent offline fallback response
- Optional local Ollama model for generative responses
- Pytest unit tests

## Setup
Python 3.10+ recommended.

```bash
python -m venv .venv
```
Activate it:
- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install and run:
```bash
pip install -r requirements.txt
streamlit run app/main.py
```
Open the local URL shown in the terminal (normally http://localhost:8501).

## Optional local LLM (Ollama)
Install Ollama from https://ollama.com/, then run:
```bash
ollama pull llama3.2
```
Start Ollama and enable **Use local Ollama model** in the app. If unavailable, the app falls back to its built-in response generator.

## Tests
```bash
pytest -q
```

## Architecture
```text
Engineer input
     |
 Streamlit UI
     |
 Incident description + evidence
     |
 TF-IDF runbook retriever ---- Synthetic runbooks
     |
 Response generator
     |                 |
 Offline fallback   Optional local Ollama
     |
 Suggestions + source references
```

## Project structure
```text
app/       Python application
data/      Synthetic incidents and runbooks
docs/      Project proposal
tests/     Automated tests
```

## Evaluation
Review the supplied sample cases for symptom identification, relevance of suggested read-only checks, source grounding, and safe-use behaviour. Record actual test results; do not claim a score until you have run and reviewed the tests.

## Limitations
- Small sample knowledge base; retrieval can miss relevant material.
- Root causes are hypotheses, not confirmed diagnoses.
- LLM output can be wrong or incomplete.
- No live device access, SSH, monitoring, ticketing, or automated remediation.

## Future work
Add OSPF/VPN cases, PDF ingestion with page citations, a larger evaluation dataset, and specialist agents for different network domains.

## Author
Mohan Mittapally

Project concept adapted from Project 11, “Incident Log to Root Cause,” in the supplied *Personal AI Project Options* catalogue.
