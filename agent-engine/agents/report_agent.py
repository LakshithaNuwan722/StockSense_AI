# agent-engine/agents/report_agent.py
from agents.inventory_agent import get_all_low_stock, get_category_summary
from agents.forecast_agent import get_product_forecast
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_full_report():
    # Get data from other agents
    low_stock = get_all_low_stock()
    category_summary = get_category_summary()
    
    # Create a simple forecast for one low stock product (if exists)
    forecast_info = ""
    if low_stock:
        first_product = low_stock[0]['name']
        forecast_info = get_product_forecast(first_product)
    
    # Build the report prompt
    prompt = f"""
    You are a professional inventory analyst.

    Low Stock Products:
    {low_stock}

    Category Summary:
    {category_summary}

    Forecast Information:
    {forecast_info}

    Please generate a clear and professional executive inventory report.
    Include:
    - Current low stock items
    - Category-wise summary
    - Key recommendations
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def report_agent(query: str) -> str:
    return generate_full_report()