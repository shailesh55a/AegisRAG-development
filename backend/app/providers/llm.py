# importing the necessary libraries
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

# import project settings
from app.core.config import settings


# create a common LLM provider function
def get_llm():

    # read which provider is selected
    provider = settings.LLM_PROVIDER.lower()

    # connecting to groq
    if provider == "groq":

        # check wheather is the API key exists
        if not settings.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing in .env")

        # return the groq model
        return ChatGroq(
            model=settings.GROQ_MODEL,
            api_key=settings.GROQ_API_KEY,
            temperature=0.2,
            max_retries=2
        )
    # conncting to ollama

    elif provider == "ollama":

        # initialize the ollama model
        return ChatOllama(
            model = settings.OLLAMA_MODEL,
            base_url = settings.OLLAMA_BASE_URL,
            temperature = 0.2,
        )

    # Handle unsupported providers

    else:
        raise ValueError(
            f"Unsupported LLM provider: {provider}"
        )