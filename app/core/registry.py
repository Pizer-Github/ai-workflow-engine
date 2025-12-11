from typing import Callable, Dict

class ToolRegistry:
    def __init__(self):
        self._registry: Dict[str, Callable] = {}

    def register(self, name: str):
        """Decorator to register a function as a tool node."""
        def decorator(func: Callable):
            self._registry[name] = func
            return func
        return decorator

    def get_tool(self, name: str) -> Callable:
        return self._registry.get(name)

    def list_tools(self):
        return list(self._registry.keys())


registry = ToolRegistry()
