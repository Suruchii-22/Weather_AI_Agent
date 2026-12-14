from langchain_groq import ChatGroq

from core.config import GROQ_API_KEY

# ChatGroq is LangChain's chat-model wrapper for Groq; Groq is used here for fast,
# low-latency LLM reasoning in routing and conversational response generation.
llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    reasoning_effort="none",
    reasoning_format="hidden",
    temperature=0,
    groq_api_key=GROQ_API_KEY,
)
