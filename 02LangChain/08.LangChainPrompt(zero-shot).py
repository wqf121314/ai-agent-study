#  通用prompt zero-shot
from langchain_community.llms.tongyi import Tongyi
from langchain_core.prompts import PromptTemplate

prompt_template=PromptTemplate.from_template(
    "我的邻居姓{lastname}, 刚生了一个{gender}, 你帮我起个名字，简单回答。"
)
model=Tongyi(model="qwen-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")

# 调用 .format注入信息
prompt_text=prompt_template.format(lastname="张",gender="女儿")
print(prompt_text)

# 调用 通义千问
# res=model.invoke(input=prompt_text)
# print(res)

# 执行链条
chain= prompt_template | model
res=chain.invoke(input={"lastname":"张","gender":"女儿"})
print(res)