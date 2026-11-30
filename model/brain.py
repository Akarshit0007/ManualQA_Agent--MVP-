from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen3.5:4b",
    temperature=0,
    num_predict=4096,
    keep_alive=0,
    reasoning=False,
)