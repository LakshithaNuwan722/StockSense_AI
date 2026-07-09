# agent-engine/orchestrator.py
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from groq import Groq
import os
from dotenv import load_dotenv

from agents.inventory_agent import inventory_agent
from agents.forecast_agent import forecast_agent
from agents.report_agent import report_agent

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Define the state
class AgentState(TypedDict):
    query: str
    intent: str
    response: str

# Intent Classifier using Groq
def classify_intent(state: AgentState) -> AgentState:
    query = state["query"]
    
    prompt = f"""
    You are an intent classifier for an inventory system.
    Classify the user query into one of these categories:
    - inventory: questions about current stock, low stock, product details
    - forecast: questions about when stock will run out, demand prediction
    - report: requests for full reports, summaries, or executive overviews

    Query: {query}

    Reply with only one word: inventory, forecast, or report
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    
    intent = response.choices[0].message.content.strip().lower()
    
    # Fallback
    if intent not in ["inventory", "forecast", "report"]:
        intent = "inventory"
    
    return {"query": query, "intent": intent, "response": ""}

# Route to correct agent
def route_to_agent(state: AgentState) -> str:
    intent = state["intent"]
    if intent == "inventory":
        return "inventory"
    elif intent == "forecast":
        return "forecast"
    else:
        return "report"

# Agent nodes
def call_inventory_agent(state: AgentState) -> AgentState:
    response = inventory_agent(state["query"])
    return {"query": state["query"], "intent": state["intent"], "response": response}

def call_forecast_agent(state: AgentState) -> AgentState:
    response = forecast_agent(state["query"])
    return {"query": state["query"], "intent": state["intent"], "response": response}

def call_report_agent(state: AgentState) -> AgentState:
    response = report_agent(state["query"])
    return {"query": state["query"], "intent": state["intent"], "response": response}

# Build the graph
def build_graph():
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("classify", classify_intent)
    workflow.add_node("inventory", call_inventory_agent)
    workflow.add_node("forecast", call_forecast_agent)
    workflow.add_node("report", call_report_agent)
    
    # Add edges
    workflow.set_entry_point("classify")
    workflow.add_conditional_edges(
        "classify",
        route_to_agent,
        {
            "inventory": "inventory",
            "forecast": "forecast",
            "report": "report"
        }
    )
    
    workflow.add_edge("inventory", END)
    workflow.add_edge("forecast", END)
    workflow.add_edge("report", END)
    
    return workflow.compile()

# Main function to run orchestrator
def run_orchestrator(query: str) -> str:
    graph = build_graph()
    result = graph.invoke({"query": query, "intent": "", "response": ""})
    return result["response"]