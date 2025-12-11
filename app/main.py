from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import uuid

from app.core.engine import WorkflowEngine, WorkflowConfig
from app.core.registry import registry

import app.workflows.code_review 

app = FastAPI(title="AI Agent Workflow Engine")


graphs: Dict[str, WorkflowConfig] = {}
runs: Dict[str, Any] = {}



class CreateGraphRequest(BaseModel):
    nodes: List[str]
    edges: Dict[str, Any]
    entry_point: str

class RunGraphRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]



@app.get("/")
def health_check():
    return {"status": "active", "available_tools": registry.list_tools()}

@app.post("/graph/create")
def create_graph(request: CreateGraphRequest):

    for node_name in request.nodes:
        if not registry.get_tool(node_name):
            raise HTTPException(status_code=400, detail=f"Tool '{node_name}' not found in registry.")
            
    graph_id = str(uuid.uuid4())
    graphs[graph_id] = WorkflowConfig(
        nodes=request.nodes,
        edges=request.edges,
        entry_point=request.entry_point
    )
    return {"graph_id": graph_id, "message": "Graph created successfully"}

@app.post("/graph/run")
async def run_graph(request: RunGraphRequest, background_tasks: BackgroundTasks):

    if request.graph_id not in graphs:
        raise HTTPException(status_code=404, detail="Graph not found")
    
    config = graphs[request.graph_id]
    

    engine = WorkflowEngine()
    

    for node_name in config.nodes:
        engine.register_node(node_name, registry.get_tool(node_name))
        
    engine.set_edges(config.edges)
    engine.set_entry_point(config.entry_point)
    
    run_id = str(uuid.uuid4())
    runs[run_id] = {"status": "running", "state": request.initial_state}






    
    try:
        result = await engine.run(request.initial_state)
        runs[run_id] = {"status": "completed", "result": result}
        return {"run_id": run_id, "final_state": result["final_state"], "logs": result["logs"]}
    except Exception as e:
        runs[run_id] = {"status": "failed", "error": str(e)}
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/graph/state/{run_id}")
def get_run_state(run_id: str):
    if run_id not in runs:
        raise HTTPException(status_code=404, detail="Run ID not found")
    return runs[run_id]
