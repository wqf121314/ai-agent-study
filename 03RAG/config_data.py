md5_path='./md5.txt'
chat_history_path='./chat_history'
# Chroma
collection_name='rag'
persist_directory='./chroma_db'

# spliter
chunk_size=1000
chunk_overlap=100
separators= ["\n\n","\n",".","!","?","。","！","？"]
max_split_chat_number=1000  # 文本分割的意图

# 相似度检索
similarity_threshold=1

embedding_model_name="text-embedding-v4"
chat_model_name="qwen3-max"
api_key="sk-eb4a4c7432894818a62a0947b444255d"

# app session
session_config = {
    "configurable": {
        "session_id": "user_001"
    }
}