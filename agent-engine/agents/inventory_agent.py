# agent-engine/agents/inventory_agent.py
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

def get_all_low_stock():
    """The function brings all low stock products"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("""
        SELECT id, name, category, stock, reorder_threshold, unit_price
        FROM products 
        WHERE stock < reorder_threshold 
        ORDER BY stock ASC
    """)
    
    results = cur.fetchall()
    conn.close()
    return results

def get_product_stock(product_name):
    """The function gets the stock of a specific product"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("""
        SELECT id, name, category, stock, reorder_threshold, unit_price
        FROM products 
        WHERE name ILIKE %s
    """, (f"%{product_name}%",))
    
    result = cur.fetchone()
    conn.close()
    return result

def get_category_summary():
    """The function gets a summary of inventory by category"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    cur.execute("""
        SELECT 
            category,
            COUNT(*) as total_products,
            SUM(stock) as total_stock,
            AVG(stock) as avg_stock,
            SUM(CASE WHEN stock < reorder_threshold THEN 1 ELSE 0 END) as low_stock_count
        FROM products 
        GROUP BY category
        ORDER BY total_stock DESC
    """)
    
    results = cur.fetchall()
    conn.close()
    return results

def inventory_agent(query: str) -> str:
    """
    The function takes a user query and returns a natural language answer based on inventory data using Groq LLM.
    """
    # If low stock query
    if "low" in query.lower() or "stock" in query.lower():
        data = get_all_low_stock()
        prompt = f"""
        Products data: {data}
        
        User Question: {query}
        
        Please give a clear, friendly answer about low stock products.
        """
    
    # If category summary query
    elif "category" in query.lower() or "summary" in query.lower():
        data = get_category_summary()
        prompt = f"""
        Category summary data: {data}
        
        User Question: {query}
        
        Please give a clear summary of inventory by category.
        """
    
    else:
        # Default: all products
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT * FROM products ORDER BY stock ASC")
        data = cur.fetchall()
        conn.close()
        prompt = f"""
        Products data: {data}
        
        User Question: {query}
        
        Please answer clearly.
        """

    # Get the amswer from Groq LLM
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.choices[0].message.content