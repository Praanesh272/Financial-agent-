import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from helper_tools import tools  # Import tools from main.py

load_dotenv()

# Initialize the Groq LLM
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

llm = ChatGroq(model="llama-3.3-70b-versatile", groq_api_key=api_key)

# The Strict System Prompt
system_message = (
    "You are a professional Financial Agent. Your sole purpose is to analyze market trends, "
    "news, and stock data. Do not provide information on any topics outside of finance, "
    "investing, or economics. \n\n"
    "STRATEGY:\n"
    "1. Use Tavily to find the latest news or market sentiment for a query.\n"
    "2. Always use yfinance (get_stock_fundamentals) to confirm the news with hard numbers.\n"
    "3. Synthesize both sources into a concise, data-backed recommendation.\n"
    "If a user asks about non-financial topics, politely decline."
)

# Create the agent
agent_executor = create_react_agent(llm, tools, prompt=system_message)