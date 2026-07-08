# agent-engine/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db_tools import test_connection
from agents.inventory_agent import inventory_agent, get_all_low_stock
from agents.forecast_agent import forecast_agent
from agents.report_agent import report_agent

app = FastAPI(title="StockSense AI Agent Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    db_status = test_connection()
    return {
        "status": "ok" if db_status else "error",
        "message": "StockSense AI is running",
        "database": "connected" if db_status else "disconnected"
    }

# ==================== Inventory Agent Endpoints ====================

@app.post("/orchestrate")
async def orchestrate(body: dict):
    query = body.get("query", "").lower()
    
    try:
        if any(word in query for word in ["report", "summary", "full report", "executive"]):
            answer = report_agent(body.get("query", ""))
        elif any(word in query for word in ["forecast", "run out", "when will", "how long"]):
            answer = forecast_agent(body.get("query", ""))
        else:
            answer = inventory_agent(body.get("query", ""))
            
        return {"answer": answer, "status": "success"}
    except Exception as e:
        return {"error": str(e), "status": "error"}

@app.get("/inventory/low-stock")
def get_low_stock_products():
    """To return Low stock products list"""
    products = get_all_low_stock()
    return {"products": products}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)