# agent-engine/orchestrator.py
from typing import TypedDict, Literal, Optional
from langgraph.graph import StateGraph, END
from groq import Groq
import os
import logging
from dotenv import load_dotenv

from agents.inventory_agent import inventory_agent
from agents.forecast_agent import forecast_agent
from agents.report_agent import report_agent

load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Define the state
class AgentState(TypedDict):
    query: str
    intent: str
    response: str
    error: Optional[str]

# Improved Intent Classifier
def classify_intent(state: AgentState) -> AgentState:
    query = state["query"]
    logger.info(f"Classifying intent for query: {query}")
    
    prompt = f"""
    You are a strict intent classifier for an inventory system.

    Classify the user query into exactly ONE of these categories:

    - inventory: Questions about stock levels, low stock or product details.
    - forecast: Questions about when stock will run out or demand prediction  OR questions about lead time, storage, reorder rules.
    - report: ONLY when the user explicitly asks for a "full report", "executive report", "inventory summary", or "overall report".

    Strict Rules:
    - If the query contains words like "lead time", "storage", "reorder minimum", "humidity", or "temperature" → classify as forecast
    - Do NOT classify as "report" unless the user clearly asks for a full/executive report

    Query: {query}

    Reply with ONLY one word: inventory, forecast, or report
    """
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1
        )
        
        intent = response.choices[0].message.content.strip().lower()
        
        # Validate intent
        if intent not in ["inventory", "forecast", "report"]:
            intent = "inventory"
            logger.warning(f"Invalid intent detected, defaulting to inventory")
        
        logger.info(f"Classified intent: {intent}")
        return {"query": query, "intent": intent, "response": "", "error": None}
        
    except Exception as e:
        logger.error(f"Error in intent classification: {str(e)}")
        return {"query": query, "intent": "inventory", "response": "", "error": str(e)}

# Route to correct agent
def route_to_agent(state: AgentState) -> str:
    intent = state.get("intent", "inventory")
    logger.info(f"Routing to agent: {intent}")
    return intent

# Agent nodes with error handling
def call_inventory_agent(state: AgentState) -> AgentState:
    try:
        response = inventory_agent(state["query"])
        return {"query": state["query"], "intent": state["intent"], "response": response, "error": None}
    except Exception as e:
        logger.error(f"Inventory agent error: {str(e)}")
        return {"query": state["query"], "intent": state["intent"], "response": "Sorry, there was an error processing your inventory request.", "error": str(e)}

def call_forecast_agent(state: AgentState) -> AgentState:
    try:
        response = forecast_agent(state["query"])
        return {"query": state["query"], "intent": state["intent"], "response": response, "error": None}
    except Exception as e:
        logger.error(f"Forecast agent error: {str(e)}")
        return {"query": state["query"], "intent": state["intent"], "response": "Sorry, there was an error processing your forecast request.", "error": str(e)}

def call_report_agent(state: AgentState) -> AgentState:
    try:
        response = report_agent(state["query"])
        return {"query": state["query"], "intent": state["intent"], "response": response, "error": None}
    except Exception as e:
        logger.error(f"Report agent error: {str(e)}")
        return {"query": state["query"], "intent": state["intent"], "response": "Sorry, there was an error generating the report.", "error": str(e)}

# Build the improved graph
def build_graph():
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("classify", classify_intent)
    workflow.add_node("inventory", call_inventory_agent)
    workflow.add_node("forecast", call_forecast_agent)
    workflow.add_node("report", call_report_agent)
    
    # Set entry point
    workflow.set_entry_point("classify")
    
    # Add conditional routing
    workflow.add_conditional_edges(
        "classify",
        route_to_agent,
        {
            "inventory": "inventory",
            "forecast": "forecast",
            "report": "report"
        }
    )
    
    # Add end edges
    workflow.add_edge("inventory", END)
    workflow.add_edge("forecast", END)
    workflow.add_edge("report", END)
    
    return workflow.compile()

# Main function with better error handling
def run_orchestrator(query: str) -> str:
    try:
        graph = build_graph()
        result = graph.invoke({
            "query": query, 
            "intent": "", 
            "response": "", 
            "error": None
        })
        
        if result.get("error"):
            logger.error(f"Orchestrator error: {result['error']}")
            return "Sorry, an error occurred while processing your request."
            
        return result["response"]
        
    except Exception as e:
        logger.error(f"Critical error in orchestrator: {str(e)}")
        return "Sorry, the system encountered an unexpected error. Please try again later."