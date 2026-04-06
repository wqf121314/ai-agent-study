# 通义千问聊天模型
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_ollama import OllamaEmbeddings

# 不传 model 默认使用 text-embeddings-v1
embed=DashScopeEmbeddings(dashscope_api_key="sk-eb4a4c7432894818a62a0947b444255d")

print(embed.embed_query("测试这段话"))
print(embed.embed_documents(["测试这段话","这是什么话","哈哈哈哈哈"]))

embedOllama=OllamaEmbeddings(model="qwen3-embedding:4b")
print(embedOllama.embed_query("测试这段话"))
print(embedOllama.embed_documents(["测试这段话","这是什么话","哈哈哈哈哈"]))