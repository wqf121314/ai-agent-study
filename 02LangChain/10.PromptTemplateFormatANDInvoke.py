

from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate, ChatPromptTemplate

"""
PromptTemplate -> StringPromptTemplate -> BasePromptTemplate -> RunnableSerializable -> Runnable
FewShotPromptTemplate -> StringPromptTemplate -> BasePromptTemplate -> RunnableSerializable -> Runnable
ChatPromptTemplate -> BasePromptTemplate -> RunnableSerializable -> Runnable
"""
template = PromptTemplate.from_template("我的邻居是{lastname}，最喜欢{hobby}")
res=template.format(lastname="李长青",hobby="旅行")
print(res,type(res))

res2 = template.invoke({"lastname":"李白","hobby":"打野"})
print(res2,type(res2))
print(res2.to_string())
