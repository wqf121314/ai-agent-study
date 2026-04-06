# 用户提问+向量库检索参考资料
from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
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

# 检索向量库
result=vector_store.similarity_search(input_text,2)
# print(result)
reference_text="["
for doc in result:
    reference_text+=doc.page_content

reference_text+="]"
print(reference_text)

# chain
def print_prompt(prompt):
    print(prompt.to_string())
    print("="*20)
    return prompt

chain=prompt|print_prompt|model|StrOutputParser()
res=chain.invoke({"input":input_text,"context":reference_text})
print(res)