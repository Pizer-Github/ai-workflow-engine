from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_run_graph():

    graph_payload = {
        "nodes": ["extract_functions", "check_complexity", "detect_issues", "evaluate_quality", "suggest_improvements"],
        "entry_point": "extract_functions",
        "edges": {
            "extract_functions": "check_complexity",
            "check_complexity": "detect_issues",
            "detect_issues": "evaluate_quality",
            "evaluate_quality": {
                "condition_key": "quality_score",
                "threshold": 95,
                "less_than_target": "suggest_improvements",
                "greater_or_equal_target": None
            },
            "suggest_improvements": "check_complexity"
        }
    }
    create_res = client.post("/graph/create", json=graph_payload)
    assert create_res.status_code == 200
    graph_id = create_res.json()["graph_id"]


    run_payload = {
        "graph_id": graph_id,
        "initial_state": {"code": "def test(): pass"}
    }
    run_res = client.post("/graph/run", json=run_payload)
    assert run_res.status_code == 200
    
    data = run_res.json()
    logs = data["logs"]
    



    nodes_visited = [log["node"] for log in logs]
    assert "suggest_improvements" in nodes_visited
    assert data["final_state"]["quality_score"] >= 95
