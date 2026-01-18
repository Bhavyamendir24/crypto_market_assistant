import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    LITELLM_API_BASE = os.getenv("LITELLM_PROXY_API_BASE")
    LITELLM_API_KEY = os.getenv("LITELLM_PROXY_GEMINI_API_KEY")
    CMC_API_KEY = os.getenv("CMC_API_KEY")
    COINDESK_API_KEY = os.getenv("COINDESK_API_KEY", "9fcd9847ecb1f2e76467353eafc02199bf1c6b66ba7ac8ca4657fdf63cedb9ac")
    LUNARCRUSH_API_KEY = os.getenv("LUNARCRUSH_API_KEY", "h2pblqj2fghy60zwytkem086amkilb5mtkia6vxh")
    MODEL_NAME = "gemini-2.0-flash-hackathon"
