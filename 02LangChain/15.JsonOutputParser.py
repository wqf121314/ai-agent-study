from langchain_community.chat_models import ChatTongyi
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import PromptTemplate


model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")
first_prompt = PromptTemplate.from_template(
    "我的邻居姓{lastname}，刚生了{gender}。"
    "请起名，并封装成JSON格式返回给我。"
    "要求严格遵守格式要求。")
second_prompt = PromptTemplate.from_template(
    "姓名:{name}，请解析这个名字的含义"
)


# 解析器
str_parser = StrOutputParser() # str 输出
json_parser = JsonOutputParser() # dict 输出


chain=first_prompt|model|json_parser
res=chain.invoke({"lastname":"李","gender":"女儿"})
print(res)
print(type(res))

chain=first_prompt|model|json_parser|second_prompt|model|str_parser
res=chain.stream({"lastname":"李","gender":"女儿"})
for chunk in res:
    print(chunk,end="",flush=True)