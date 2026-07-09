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
    
    # RAG retrieval
    rag_context = retrieve_context("product storage temperature lead time reorder rules")
    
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

    Please generate a clear and professional executive inventory report.
    Include key numbers, recommendations, and any relevant information from the documents.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def report_agent(query: str) -> str:
    return generate_full_report()