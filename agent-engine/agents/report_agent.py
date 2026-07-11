# agent-engine/agents/report_agent.py
from agents.inventory_agent import get_all_low_stock, get_category_summary
from agents.forecast_agent import get_product_forecast
from rag.retriever import retrieve_context
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_full_report():
    low_stock = get_all_low_stock()
    category_summary = get_category_summary()
    
    forecast_info = ""
    if low_stock:
        first_product = low_stock[0]['name']
        forecast_info = get_product_forecast(first_product)
    
    # Improved RAG retrieval
    rag_context = retrieve_context("lead time reorder minimum storage temperature humidity")
    
    prompt = f"""
    You are a professional inventory analyst.

    Low Stock Products:
    {low_stock}

    Category Summary:
    {category_summary}

    Forecast Information:
    {forecast_info}

    Additional Information from Documents:
    {rag_context}

    Generate a **concise, clear and professional** executive inventory report using this exact format:

    **Executive Inventory Report**

    **Summary**
    - Low Stock Products: [number]
    - Most Critical: [Product name] (~[days] days until stockout)

    **Low Stock Items**
    - [Product]: [stock] units (~[days] days left)
    - [Product]: [stock] units
    - ... (list all low stock items)

    **Category Overview**
    - [Category]: [products] products, [total] units ([low] low)
    - ...

    **Urgent Actions**
    - [High Priority] Reorder [quantity] units of [Product] immediately (stockout expected in ~[X] days)
    - [Medium Priority] Review and reorder the following items within 3-5 days: [Product], [Product]
    - [Recommendation] Verify lead times and minimum reorder quantities for all low-stock items

    **Documents Info**
    - [Product]: Lead time [X] days, Min reorder [Y] units
    - ...
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def report_agent(query: str) -> str:
    return generate_full_report()