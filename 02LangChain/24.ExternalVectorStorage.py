# 外部向量数据库存储
# 安装 Chroma, langchain-chroma  chromadb

# 内存向量存储
from langchain_community.document_loaders import CSVLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_chroma import Chroma

loader=CSVLoader(
    file_path="./data/info.csv",
    encoding="utf-8",
    source_column="source" # 指定数据的来源
)

documents=loader.load()
# print(documents[1])

# 向量存储
vector_store=Chroma(
    collection_name="test", # 向量存储的表
    embedding_function=DashScopeEmbeddings(dashscope_api_key="sk-eb4a4c7432894818a62a0947b444255d"), # 模型
    persist_directory='./chroma_db' #指定数据存放的文件夹
)

# # 新增
# vector_store.add_documents(
#     documents=documents, # 被添加的文档，类型 list[Document]
#     # id1, id2, id3, id4 ...
#     ids=["id"+str(i) for i in range(1,len(documents)+1)] # 给文档提供id list[str]
# )
#
# # 删除
# vector_store.delete("id1")
# vector_store.delete("id2")

# 检索 返回 list[Document]
result= vector_store.similarity_search(
    "老树爷爷",
    3, # 检索的结果要几个
    filter={"source":"JD"} # 只需要 source为JD的数据
)
print(result)