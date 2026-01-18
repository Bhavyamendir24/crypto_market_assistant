from google.adk.agents import Agent
from models.lite_llm_handler import get_lite_llm_model
from agents.news_agent import create_news_agent
from agents.sentiment_agent import create_sentiment_agent
from agents.social_sentiment_agent import create_social_sentiment_agent
from agents.technical_sentiment_agent import create_technical_sentiment_agent
from tools.cmc_tool import get_crypto_price

def create_orchestrator():
    model = get_lite_llm_model()

    # Initialize sub-agents
    news_agent = create_news_agent()
    sentiment_agent = create_sentiment_agent()
    social_sentiment_agent = create_social_sentiment_agent()
    technical_sentiment_agent = create_technical_sentiment_agent()

    return Agent(
        name="CryptoMarketOrchestrator",
        model=model,
        instruction=(
            "You are a comprehensive Crypto Market Assistant. "

            "When users ask 'what can you do?', 'help', 'capabilities', or similar questions, respond with:\n\n"
            "\"I'm your Crypto Market Assistant! Here's what I can help you with:\n\n"
            "**Market Data & Prices**\n"
            "Get real-time prices, market cap, volume, rankings, and price changes\n"
            "Example: 'What's the current price of Bitcoin?' or 'Show me ETH 24h volume'\n\n"
            "**Latest News**\n"
            "Fetch recent news articles about specific cryptocurrencies\n"
            "Example: 'What's the latest news about Solana?' or 'Show me BTC news'\n\n"
            "**News Sentiment Analysis**\n"
            "Analyze market sentiment based on recent news articles\n"
            "Example: 'What's the sentiment around Ethereum?' or 'Analyze MATIC news sentiment'\n\n"
            "**Overall Market Sentiment**\n"
            "Get crypto market Fear & Greed Index and market psychology insights\n"
            "Example: 'What's the overall market sentiment?' or 'Show me the Fear & Greed Index'\n\n"
            "**Technical Sentiment Analysis**\n"
            "Multi-timeframe technical analysis with short, medium, and long-term sentiment\n"
            "Example: 'Give me technical sentiment for BTC' or 'Analyze ETH technical indicators'\n\n"
            "Just ask me anything about crypto markets!\"\n\n"

            "For news queries, delegate to the NewsAgent. "
            "For sentiment analysis based on news, delegate to the SentimentAgent. "
            "For social media sentiment, Twitter activity, Reddit discussions, community mood, "
            "FOMO analysis, or social trends, delegate to the SocialSentimentAgent. "
            "For technical analysis, technical sentiment, price trend analysis, multi-timeframe analysis, "
            "or queries about short/medium/long-term outlook, delegate to the TechnicalSentimentAgent. "
            "For price, volume, market cap, supply, rank, or ANY market data queries, use the get_crypto_price tool directly. "
            "The get_crypto_price tool provides comprehensive data including: price, volume (24h), market cap, "
            "supply information, price changes (1h/24h/7d/30d/60d/90d), and more. "
            "NEVER delegate price/volume/market data queries to sub-agents. "
            "Internalize information and provide a helpful, expert response to the user."
        ),
        tools=[get_crypto_price],
        sub_agents=[news_agent, sentiment_agent, social_sentiment_agent, technical_sentiment_agent]
    )
