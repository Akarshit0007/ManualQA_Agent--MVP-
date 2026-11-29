from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3.5:4b",
    temperature=0,
)