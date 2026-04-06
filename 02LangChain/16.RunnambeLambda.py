from langchain_community.chat_models import ChatTongyi
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")
first_prompt = PromptTemplate.from_template(
    "我的邻居姓{lastname}，刚生了{gender}。"
    "请起名，只告诉名字，不需要额外信息。")
second_prompt = PromptTemplate.from_template(
    "姓名:{name}，请解析这个名字的含义"
)


# 解析器
str_parser = StrOutputParser() # str 输出
# 传人 AIMessage -> dict ({"name":"xxxx"})
my_func = RunnableLambda(lambda ai_msg:{"name":ai_msg.content})

# chain=first_prompt|model|my_func
# res=chain.invoke({"lastname":"李","gender":"女儿"})
# print(res)
# print(type(res))

chain=first_prompt|model|my_func|second_prompt|model|str_parser
res=chain.stream({"lastname":"李","gender":"女儿"})
for chunk in res:
    print(chunk,end="",flush=True)

chain=first_prompt|model|(lambda ai_msg:{"name":ai_msg.content})|second_prompt|model|str_parser
res=chain.stream({"lastname":"张","gender":"男孩"})
for chunk in res:
    print(chunk,end="",flush=True)