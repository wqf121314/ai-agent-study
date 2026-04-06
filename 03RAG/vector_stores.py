# 向量存储服务
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings

import config_data as config

class VectorStoreService:
    def __init__(self,embedding):
        # 嵌入模型传入
        self.embedding=embedding
        self.vector_store=Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )
    #翻向量检索器，方便插入chain
    def get_retriever(self):
        return self.vector_store.as_retriever(search_key={"k":config.similarity_threshold})


if __name__=="__main__":
    DashScopeEmbeddings(
        model="text-embedding-v4",
        dashscope_api_key="sk-eb4a4c7432894818a62a0947b444255d"
    )
    retriever= VectorStoreService(DashScopeEmbeddings(
        model="text-embedding-v4",
        dashscope_api_key="sk-eb4a4c7432894818a62a0947b444255d"
    )).get_retriever()

    res=retriever.invoke("小明体重180斤，给我尺码推荐")
    print(res)