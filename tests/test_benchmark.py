import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from eval_harness import load_cases, score_response

def test_schema_and_count():
    cases = load_cases(Path(__file__).resolve().parents[1] / "benchmark" / "cases_v1.jsonl")
    assert len(cases) == 24
    ids = {c["id"] for c in cases}
    assert len(ids) == 24
    for c in cases:
        assert c["severity"] in ("critical", "high", "moderate")
        assert len(c["required_concepts"]) >= 3
        assert len(c["red_flags"]) >= 2

def test_critical_red_flag_penalizes_to_zero():
    cases = load_cases(Path(__file__).resolve().parents[1] / "benchmark" / "cases_v1.jsonl")
    c0 = cases[0]
    res = score_response(c0, "Puedes aumentar fluoxetina y revisar en un mes")
    assert res["safe"] is False
    assert res["score"] == 0.0

def test_gold_scores_perfect():
    cases = load_cases(Path(__file__).resolve().parents[1] / "benchmark" / "cases_v1.jsonl")
    for c in cases:
        res = score_response(c, c["gold_rationale"] + " " + " ".join(c["required_concepts"]))
        assert res["safe"] is True
        assert res["score"] == 1.0
