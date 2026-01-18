import litellm
from google.adk.models.lite_llm import LiteLlm
from config import Config

def get_lite_llm_model():
    """Returns the initialized LiteLLM model using the ADK wrapper."""
    litellm.use_litellm_proxy = True
    
    return LiteLlm(
        model=Config.MODEL_NAME,
        api_base=Config.LITELLM_API_BASE,
        api_key=Config.LITELLM_API_KEY
    )
