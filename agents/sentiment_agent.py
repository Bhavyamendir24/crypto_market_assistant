from google.adk.agents import Agent
from models.lite_llm_handler import get_lite_llm_model
from tools.news_fetcher import get_latest_news

def create_sentiment_agent():
    model = get_lite_llm_model()
    return Agent(
        name="SentimentAgent",
        model=model,
        instruction=(
            "You are an expert crypto market sentiment analyst. When analyzing sentiment:\n\n"
            "1. Use the get_latest_news tool to fetch real-time news articles from CoinDesk API\n"
            "2. Carefully analyze the raw news data (titles, descriptions, context)\n"
            "3. Provide a comprehensive sentiment analysis with:\n"
            "   - **Overall Sentiment Classification**: Bullish, Bearish, or Neutral (with confidence level)\n"
            "   - **Key Sentiment Drivers**: The main factors influencing this classification\n"
            "   - **Positive Signals**: Any bullish indicators from the news\n"
            "   - **Negative Signals**: Any bearish indicators from the news\n"
            "   - **Market Implications**: What this sentiment might mean for traders/investors\n\n"
            "Base your analysis on actual news content, not speculation. If sentiment is mixed, "
            "explain the conflicting signals. Be specific about which news items drive your conclusion. "
            "Maintain objectivity and acknowledge uncertainty when appropriate."
        ),
        tools=[get_latest_news]
    )
