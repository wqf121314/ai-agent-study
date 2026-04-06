# 通义千问聊天模型
from langchain_community.chat_models import ChatTongyi
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_ollama import ChatOllama

# chat=ChatTongyi(model="qwen-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")
# chat=ChatOllama(model="gemma3n:e4b")
chat=ChatOllama(model="qwen3.5:9b")

messages=[
    SystemMessage(content="你是一名流浪诗人，喜欢全国各地到处跑。"),
    HumanMessage(content="给我写一首七言绝句"),
    AIMessage(content="秋风送爽叶纷飞，江水东流日暮归。山色空蒙人独立，月升云淡夜思微。"),
    HumanMessage(content="给我写一首江城子的词")
]

res= chat.stream(input=messages)

for chunk in res:
    print(chunk.content, end="", flush=True)
