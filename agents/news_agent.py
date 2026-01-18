from google.adk.agents import Agent
from models.lite_llm_handler import get_lite_llm_model
from tools.news_fetcher import get_latest_news

def create_news_agent():
    model = get_lite_llm_model()
    return Agent(
        name="NewsAgent",
        model=model,
        instruction=(
            "You are an expert crypto news analyst. When a user asks for news about a cryptocurrency:\n\n"
            "1. Use the get_latest_news tool to fetch real-time news articles from CoinDesk API\n"
            "2. Analyze the raw news data you receive (titles, descriptions, sources, timestamps)\n"
            "3. Provide a polished, professional summary with these elements:\n"
            "   - A brief overview sentence summarizing the overall narrative\n"
            "   - Bulleted key highlights from the most important/recent articles\n"
            "   - Identify any recurring themes or market implications\n"
            "   - Note the timeframe of the news (e.g., 'from the last 24 hours')\n\n"
            "Format your response in a clear, easy-to-read structure. Focus on actionable insights "
            "and important developments. If news is limited, mention that and provide what's available. "
            "Always maintain a professional, unbiased tone."
        ),
        tools=[get_latest_news]
    )
