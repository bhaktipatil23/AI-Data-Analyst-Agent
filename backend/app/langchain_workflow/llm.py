from langchain_community.chat_models import ChatOllama

llm = ChatOllama(
    model="llama3",   # or your OLLAMA_MODEL
    base_url="http://localhost:11434",
    temperature=0
)