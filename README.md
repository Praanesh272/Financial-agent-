<<<<<<< HEAD
# 🎙️ Voice-Activated Financial AI Agent

A real-time, voice-interactive financial assistant powered by **Groq**, **LangGraph**, and **Llama 3**. This agent listens to your investment queries, analyzes live market data and news, and speaks back meaningful, data-backed insights.

## ✨ Key Features
- **🗣️ Voice-to-Voice Interface**: Speak your questions and receive spoken answers instantly.
- **⚡ Ultra-Fast Inference**: Uses Groq's LPU inference engine for low-latency responses.
- **📈 Real-Time Market Data**: Integrates **Yahoo Finance** for hard numbers (Price, P/E, Market Cap).
- **📰 Smart Web Search**: Uses **Tavily Search API** to fetch the latest financial news and sentiment.
- **🧠 ReAct Agent**: Intelligent reasoning loop that combines news and data before answering.

## 🛠️ Tech Stack
- **AI Models**: Llama 3.3-70b (Reasoning) & Whisper-large-v3 (Transcription) via Groq.
- **Frameworks**: LangChain, LangGraph.
- **Tools**: `yfinance`, `TavilySearch`, `pyttsx3` (TTS).
- **Environment**: Python 3.x.

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- [Groq API Key](https://console.groq.com/)
- [Tavily API Key](https://tavily.com/)

### Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/voice_agent.git
    cd voice_agent
    ```

2.  **Create and activate a virtual environment**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up Environment Variables**
    Create a `.env` file in the root directory:
    ```env
    GROQ_API_KEY=your_groq_api_key_here
    TAVILY_API_KEY=your_tavily_api_key_here
    ```

### Usage

Run the financial agent:
```bash
python financial_agent.py
```

1.  Wait for the prompt **"Press Enter to start recording"**.
2.  Press Enter and ask a question (e.g., *"How is Apple's stock performing today?"*).
3.  The agent will transcribe your voice, research the data, and speak the answer back to you.

## 📂 Project Structure
- `financial_agent.py`: Main entry point handling voice loop and coordination.
- `llm.py`: Logic for the LangGraph agent and LLM initialization.
- `helper_tools.py`: Definitions for financial and search tools.
- `record_function.py`: Audio recording utility.
=======
# Financial-agent-
Developed a Financial  AI agent that tells about the current market trends.
>>>>>>> 64663fc4763e77e7d93ee654506194e1e0e38774
