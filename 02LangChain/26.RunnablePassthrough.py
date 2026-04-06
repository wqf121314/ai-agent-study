# 将向量检索加入到链中
from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore

model=ChatTongyi(model="qwen-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","以我提供的已知参考资料为主，简介和专业的回答用户问题。参考资料:{context}"),
        ("user","用户提问:{input}")
    ]
)

vector_store=InMemoryVectorStore(
    embedding=DashScopeEmbeddings(
        model="text-embedding-v4",
        dashscope_api_key="sk-eb4a4c7432894818a62a0947b444255d"
    )
)

# 准备向量库资料
# 传入一个list[str]
vector_store.add_texts(["减肥就是要少吃多练","在减肥期间吃东西很重要，清淡少油控制卡路里摄入并运动起来","跑步是很好的运动哦"])
input_text="怎么减肥？"

# langchain中向量存储对象,retriever可以返回Runnable对象
# result=vector_store.similarity_search(input_text,2)
retriever=vector_store.as_retriever(search_kwages={"k":2})
"""
retriever: 
    输入：用户提问，str
    输出：向量库的检索结果，list[document]
prompt：
    输入：用户提问+向量库的检索结果, dict
    输出：完整的提示词 , PromptValue
"""
# chain
def print_prompt(prompt):
    print(prompt.to_string())
    print("="*20)
    return prompt

# 将参考资料转换为str 给prompt
def format_func(docs: list[Document]):
    if not docs:
        return "无相关参考资料"

    formatted_str = "["
    for doc in docs:
        formatted_str += doc.page_content
    formatted_str += "]"

    return formatted_str

chain=(
    {"input":RunnablePassthrough(),"context":retriever|format_func}|prompt|print_prompt|model|StrOutputParser()
)
res=chain.invoke(input_text)
print(res)