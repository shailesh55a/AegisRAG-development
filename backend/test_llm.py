
# Load environment variables first
from dotenv import load_dotenv
load_dotenv(".env")

### Import required libraries
import os
from app.providers.llm import get_llm
from langfuse import get_client
from langfuse.langchain import CallbackHandler


# Main test function
def main():

    print("\n### AegisRAG + Langfuse Test ###")

    # Check Langfuse credentials
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    secret_key = os.getenv("LANGFUSE_SECRET_KEY")

    if not public_key or not secret_key:
        print("Langfuse credentials are missing.")
        return

    print("Langfuse credentials detected.")

    # Initialize Langfuse
    langfuse = get_client()

    # Create tracing handler
    langfuse_handler = CallbackHandler()

    # Initialize LLM
    llm = get_llm()

    # Send traced request
    response = llm.invoke(
        "Explain RAG in simple words in 3 lines.",
        config={
            "callbacks": [langfuse_handler],
            "run_name": "aegisrag-llm-test"
        }
    )

    # Display response
    print("\n### LLM RESPONSE ###")
    print(response.content)

    # Flush traces
    langfuse.flush()

    print("\n### LANGFUSE TRACE SUBMITTED ###")


# Execute test
if __name__ == "__main__":
    main()