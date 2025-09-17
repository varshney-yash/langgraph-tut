# Hello World Graph
from typing import Dict, TypedDict
from langgraph.graph import StateGraph

# state -- shared data structure that keeps track of the applications memory
class AgentState(TypedDict):
    message: str
    
# docstrings are important since it tells the agent what the function does
def greeting_node(state: AgentState) -> AgentState:
    """"
        Simple node that adds a greeting message to the state 
    """
    state['message'] = f'Hey, {state['message']}! How is your day going?'
    return state

graph = StateGraph(AgentState)
graph.add_node("greeter", greeting_node)
graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app = graph.compile()

result = app.invoke({"message": "Yash"})

print(result['message'])
