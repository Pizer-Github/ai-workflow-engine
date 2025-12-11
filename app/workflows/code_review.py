import random
from app.core.registry import registry

@registry.register("extract_functions")
def extract_functions(state: dict) -> dict:
    code = state.get("code", "")

    state["functions"] = [f for f in code.split("def ") if f.strip()]
    state["logs"] = state.get("logs", []) + ["Extracted functions."]
    return state

@registry.register("check_complexity")
def check_complexity(state: dict) -> dict:

    complexity = random.randint(1, 10)
    state["complexity_score"] = complexity
    return state

@registry.register("detect_issues")
def detect_issues(state: dict) -> dict:

    issues = []
    if state.get("complexity_score", 0) > 5:
        issues.append("Complexity too high")
    

    if state.get("improvements_made", False):
        issues = []
        
    state["issues"] = issues
    return state

@registry.register("evaluate_quality")
def evaluate_quality(state: dict) -> dict:

    issues = state.get("issues", [])
    if issues:
        state["quality_score"] = 50
    else:
        state["quality_score"] = 90
    return state

@registry.register("suggest_improvements")
def suggest_improvements(state: dict) -> dict:
    state["code"] = state["code"] + "\n
    state["improvements_made"] = True

    state["complexity_score"] = 2 
    state["logs"] = state.get("logs", []) + ["Applied improvements."]
    return state
