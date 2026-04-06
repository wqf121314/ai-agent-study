# 通义千问
from langchain_ollama import OllamaLLM

model=OllamaLLM(model="gemma3n:e4b")

#调用invoke向模型提问
res= model.invoke(input="你是谁?")
print(res)
