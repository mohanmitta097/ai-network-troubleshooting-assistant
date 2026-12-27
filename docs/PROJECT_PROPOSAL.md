# Project Proposal: AI-Powered Network Troubleshooting Assistant

**Submitted by:** Mohan Mittapally  
**Category:** Generative AI / Retrieval-Augmented Generation  
**Project basis:** Project 11 — Incident Log to Root Cause, from the supplied *Personal AI Project Options* catalogue.

## Problem
Network engineers review incident descriptions, logs, command output, and runbooks to investigate faults. Finding the relevant steps can take time, especially for junior engineers.

## Objectives
- Accept an incident description and optional sample output.
- Retrieve relevant troubleshooting guidance from local runbooks.
- Present possible causes as hypotheses, not confirmed facts.
- Suggest read-only verification checks.
- Display the source runbooks.
- Evaluate with synthetic scenarios.

## Scope
Initial scenarios: BGP neighbour down, interface down, and device unreachable. The application does not connect to routers, execute commands, or change configurations.

## Architecture
User input → Streamlit UI → TF-IDF runbook retrieval → response generator → guidance and source documents. Optional local Ollama integration provides generative responses; offline fallback mode is available.

## Technology
Python, Streamlit, scikit-learn TF-IDF, optional Ollama, and pytest.

## Data
Synthetic incident examples and synthetic training runbooks. No customer or confidential production information is needed.

## Evaluation
Review symptom identification, relevance of read-only checks, source grounding, and safe-use behaviour. Record actual results after testing; do not claim an accuracy score in advance.

## Responsible use
This is an advisory educational prototype. AI output may be wrong. A qualified engineer must validate suggestions against official vendor documentation and approved procedures.

## Future improvements
Add OSPF and VPN scenarios, PDF ingestion with citations, a larger evaluation set, and specialist agents for different network domains.
