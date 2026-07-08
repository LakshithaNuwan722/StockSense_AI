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
    """Low stock products සියල්ලම ගෙන එන function එක"""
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
    """නිශ්චිත product එකක stock එක ගෙන එන function එක"""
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
    """Category අනුව stock summary එකක් ගෙන එන function එක"""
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
    User query එකට අනුව inventory data එක ගෙන Groq LLM එකෙන් natural language answer එකක් දෙන function එක
    """
    # Low stock query එකක් නම්
    if "low" in query.lower() or "stock" in query.lower():
        data = get_all_low_stock()
        prompt = f"""
        Products data: {data}
        
        User Question: {query}
        
        Please give a clear, friendly answer about low stock products.
        """
    
    # Category summary එකක් නම්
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

    # Groq LLM එකෙන් answer එක ගන්න
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.choices[0].message.content