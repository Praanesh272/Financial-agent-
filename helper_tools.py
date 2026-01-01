import warnings
# Suppress warnings from langchain_tavily regarding field shadowing
warnings.filterwarnings("ignore", message="Field name .* shadows an attribute in parent .*")

import os
import yfinance as yf
from langchain_tavily import TavilySearch
from langchain_core.tools import tool
from dotenv import load_dotenv

load_dotenv()

# Initialize Tavily Search
tavily_tool = TavilySearch(max_results=3)

@tool
def get_stock_fundamentals(ticker: str):
    """
    Fetch key financial metrics for a stock ticker. 
    Use this to verify market news with real data like Price, P/E Ratio, and Market Cap.
    """
    stock = yf.Ticker(ticker)
    info = stock.info
    return {
        "price": info.get("currentPrice"),
        "pe_ratio": info.get("trailingPE"),
        "market_cap": info.get("marketCap"),
        "revenue_growth": info.get("revenueGrowth"),
        "summary": info.get("longBusinessSummary")[:200] + "..."
    }

tools = [tavily_tool, get_stock_fundamentals]


