from langchain_ollama import OllamaLLM

model=OllamaLLM(model="gemma3n:e4b")

res= model.stream(input="你是谁? 有什么特色？")

for chunk in res:
    print(chunk, end="", flush=True)
