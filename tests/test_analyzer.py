
from pathlib import Path
from app.analyzer import identify_topic, build_fallback_analysis
from app.retriever import RunbookRetriever

ROOT = Path(__file__).resolve().parents[1]

def test_bgp_topic():
    assert identify_topic("BGP neighbour is down") == "BGP neighbour"

def test_interface_topic():
    assert identify_topic("uplink interface is down") == "Interface"

def test_reachability_topic():
    assert identify_topic("device is unreachable") == "Device reachability"

def test_retriever_finds_bgp_runbook():
    r = RunbookRetriever(ROOT / "data" / "runbooks")
    results = r.search("BGP neighbour peer session down")
    assert results and results[0]["source"] == "bgp_neighbor_down.md"

def test_response_marks_causes_as_unconfirmed():
    r = RunbookRetriever(ROOT / "data" / "runbooks")
    docs = r.search("BGP neighbour down")
    answer = build_fallback_analysis("BGP neighbour down", "", docs)
    assert "not proof" in answer["summary"]
