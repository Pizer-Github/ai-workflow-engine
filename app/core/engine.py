import asyncio
from typing import Dict, Any, Callable, Optional, List
from pydantic import BaseModel


State = Dict[str, Any]
NodeFunction = Callable[[State], State]

class WorkflowConfig(BaseModel):
    nodes: List[str]
    edges: Dict[str, Any]
    entry_point: str

class WorkflowEngine:
    def __init__(self):
        self.nodes: Dict[str, NodeFunction] = {}
        self.edges: Dict[str, Any] = {}
        self.entry_point: Optional[str] = None

    def register_node(self, name: str, func: NodeFunction):
        self.nodes[name] = func

    def set_edges(self, edges: Dict[str, Any]):
        self.edges = edges

    def set_entry_point(self, node_name: str):
        self.entry_point = node_name

    async def run(self, initial_state: State) -> Dict[str, Any]:
        if not self.entry_point:
            raise ValueError("No entry point defined.")

        current_node = self.entry_point
        state = initial_state.copy()
        execution_log = []
        step_count = 0
        MAX_STEPS = 20

        while current_node and step_count < MAX_STEPS:
            if current_node not in self.nodes:
                raise ValueError(f"Node '{current_node}' not found in registry.")


            execution_log.append({"step": step_count, "node": current_node, "state_snapshot": state.copy()})
            

            func = self.nodes[current_node]
            

            if asyncio.iscoroutinefunction(func):
                state = await func(state)
            else:
                state = func(state)


            next_step = self.edges.get(current_node)

            if next_step is None:

                current_node = None
            elif isinstance(next_step, str):

                current_node = next_step
            elif isinstance(next_step, dict):



                key = next_step.get("condition_key")
                threshold = next_step.get("threshold")
                


                current_val = state.get(key, 0)
                
                if current_val < threshold:
                    current_node = next_step.get("less_than_target")
                else:
                    current_node = next_step.get("greater_or_equal_target")
            
            step_count += 1

        execution_log.append({"step": step_count, "node": "END", "state_snapshot": state.copy()})
        return {"final_state": state, "logs": execution_log}
