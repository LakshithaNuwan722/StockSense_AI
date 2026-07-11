# agent-engine/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db_tools import test_connection
from orchestrator import run_orchestrator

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

@app.post("/orchestrate")
async def orchestrate(body: dict):
    query = body.get("query", "")
    try:
        # Use LangGraph Orchestrator
        answer = run_orchestrator(query)
        return {"answer": answer, "status": "success"}
    except Exception as e:
        return {"error": str(e), "status": "error"}
    
# ==================== Low Stock Endpoint ====================
@app.get("/inventory/low-stock")
def get_low_stock_products():
    from agents.inventory_agent import get_all_low_stock
    products = get_all_low_stock()
    return {"products": products}    

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

# ==================== Update Stock Endpoint (for Webhook) ====================
from pydantic import BaseModel

class StockUpdate(BaseModel):
    productId: int
    newStock: int

@app.post("/update-stock")
def update_stock(data: StockUpdate):
    from agents.inventory_agent import get_db_connection
    
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute(
        "UPDATE products SET stock = %s WHERE id = %s",
        (data.newStock, data.productId)
    )
    conn.commit()
    conn.close()
    
    return {"status": "success", "message": "Stock updated"}