# 通义千问
from langchain_community.llms.tongyi import Tongyi

model=Tongyi(model="qwen-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")

#调用invoke向模型提问
res= model.invoke(input="你是谁?")
print(res)
