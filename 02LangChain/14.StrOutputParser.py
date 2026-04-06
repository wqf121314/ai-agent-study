from langchain_community.chat_models import ChatTongyi
from langchain_core.messages import AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate


model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")
prompt = PromptTemplate.from_template("我的邻居姓{lastname}，刚生了{gender}。请起名，无需告诉我其他内容。")

# Error: ValueError: Invalid input type <class 'langchain_core.messages.ai.AIMessage'>. Must be a PromptValue, str, or list of BaseMessages.
# chain=prompt|model|model
# res=chain.invoke({"lastname":"李","gender":"女儿"})
# print(res)

# 简单字符串解析器
parser = StrOutputParser()
chain=prompt|model|parser|model
res:AIMessage=chain.invoke({"lastname":"李","gender":"女儿"})
print(res.content)
print(type(res))

chain=prompt|model|parser|model|parser
res:str=chain.invoke({"lastname":"李","gender":"女儿"})
print(res)
print(type(res))