# agent-engine/agents/forecast_agent.py
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv
from groq import Groq
from rag.retriever import retrieve_context

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

def get_product_forecast(product_name: str):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("""
        SELECT id, name, stock, reorder_threshold 
        FROM products 
        WHERE name ILIKE %s
    """, (f"%{product_name}%",))
    
    product = cur.fetchone()
    
    if not product:
        conn.close()
        return f"Sorry, I couldn't find any product matching '{product_name}'."

    product_id = product['id']
    current_stock = product['stock']
    product_name = product['name']

    # Get sales data (last 30 days)
    cur.execute("""
        SELECT 
            COALESCE(AVG(quantity_sold), 1) as avg_daily_sales,
            COALESCE(SUM(quantity_sold), 0) as total_30_days
        FROM sales_history 
        WHERE product_id = %s 
        AND sale_date >= CURRENT_DATE - INTERVAL '30 days'
    """, (product_id,))
    
    sales_data = cur.fetchone()
    avg_daily = float(sales_data['avg_daily_sales']) if sales_data['avg_daily_sales'] else 1
    total_30 = sales_data['total_30_days'] or 0

    conn.close()

    # === Improved Calculations ===
    days_until_stockout = current_stock / avg_daily if avg_daily > 0 else 999
    
    # New logic: 21 days buffer + 7 days safety stock
    base_reorder = int(avg_daily * 21)
    safety_stock = int(avg_daily * 7)
    recommended_reorder = base_reorder + safety_stock

    # Try to get lead time from RAG
    rag_context = retrieve_context(f"{product_name} lead time reorder rules")
    
    # Build improved prompt
    prompt = f"""
    You are a professional inventory forecasting assistant.

    Product: {product_name}
    Current Stock: {current_stock} units
    Average Daily Sales (last 30 days): {avg_daily:.1f} units
    Total sold in last 30 days: {total_30} units
    Estimated days until stockout: {days_until_stockout:.0f} days

    Recommended Reorder: {recommended_reorder} units 
    (21-day buffer + 7-day safety stock)

    Additional context from documents:
    {rag_context}

    Generate a **concise and clear** forecasting report using this format:

    **{product_name} Forecast**
    - Current Stock: {current_stock} units
    - Avg Daily Sales: {avg_daily:.1f} units
    - Days Until Stockout: ~{days_until_stockout:.0f} days
    - Recommended Reorder: {recommended_reorder} units

    Key Insight: [One short sentence]

    Documents Info:
    - Lead Time: [from documents if available]
    - Min Reorder: [from documents if available]
    - Storage: [from documents if available]
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def forecast_agent(query: str) -> str:
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("SELECT name FROM products")
    all_products = [row['name'].lower() for row in cur.fetchall()]
    conn.close()

    query_lower = query.lower()
    
    found_product = None
    for product in all_products:
        if product in query_lower:
            found_product = product
            break
    
    if found_product:
        return get_product_forecast(found_product)
    else:
        return "Please specify a product name clearly. Example: 'When will Wireless Mouse run out?'"