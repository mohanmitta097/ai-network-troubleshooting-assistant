
from pathlib import Path
import sys
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.retriever import RunbookRetriever
from app.generator import generate_analysis

st.set_page_config(page_title="AI Network Troubleshooting Assistant", page_icon="🛠️", layout="wide")
st.title("🛠️ AI-Powered Network Troubleshooting Assistant")
st.caption("Educational prototype | Runbook retrieval + troubleshooting guidance")

with st.sidebar:
    st.header("Settings")
    use_ollama = st.checkbox("Use local Ollama model", value=False)
    model = st.text_input("Ollama model", "llama3.2", disabled=not use_ollama)
    st.info("Advisory only: no device connection, command execution, or configuration changes.")

@st.cache_resource
def get_retriever():
    return RunbookRetriever(ROOT / "data" / "runbooks")

retriever = get_retriever()
left, right = st.columns(2)
with left:
    incident = st.text_area("Describe the network incident",
        placeholder="Example: BGP neighbour is down on a Juniper lab router.", height=150)
with right:
    evidence = st.text_area("Sample command output or log (optional)",
        placeholder="Paste synthetic or sanitised read-only output.", height=150)

top_k = st.slider("Runbook sources to retrieve", 1, 3, 3)
if st.button("Analyse incident", type="primary", use_container_width=True):
    if not incident.strip():
        st.warning("Enter an incident description first.")
    else:
        with st.spinner("Searching runbooks..."):
            found = retriever.search(incident + "\\n" + evidence, top_k)
            result, mode = generate_analysis(incident, evidence, found, use_ollama, model)
        st.subheader("Troubleshooting analysis")
        st.caption(f"Generation mode: {mode}")
        if "markdown" in result:
            st.markdown(result["markdown"])
        else:
            st.markdown("#### Summary")
            st.write(result["summary"])
            st.markdown("#### Possible causes — hypotheses only")
            for x in result["possible_causes"]:
                st.write("- " + x)
            st.markdown("#### Read-only checks")
            for x in result["checks"]:
                st.write("- " + x)
            st.markdown("#### Recommended next step")
            st.write(result["next_step"])
            st.warning(result["caution"])

        st.subheader("Retrieved runbook sources")
        if found:
            for doc in found:
                with st.expander(f"{doc['title']} | {doc['source']} | score {doc['score']:.2f}"):
                    st.markdown(doc["content"])
        else:
            st.info("No matching runbook found. Add relevant material or make the incident description more specific.")

st.divider()
st.caption("Always validate suggestions against official vendor documentation and approved operational procedures.")
