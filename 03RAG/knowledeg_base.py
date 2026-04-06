"""
知识库
"""
import hashlib
import os.path

from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime
import config_data as config

# check_md5 检查传入的md5字符串师傅已经被处理过了
def check_md5(md5_str:str):
    if not os.path.exists(config.md5_path):
        open(config.md5_path,'w',encoding='utf-8').close()
        return False
    else:
        for line in open(config.md5_path,'r',encoding='utf-8').readlines():
            line = line.strip()  # 处理字符串前后的空格和回车
            if line==md5_str:
                return True
        return False

# save_md5 将传入的md5字符串记录到文件并保存
def save_md5(md5_str:str):
    with open(config.md5_path,'a',encoding='utf-8') as f:
        f.write(md5_str+'\n')

# get_string_md5 将换入的字符串转换为md5字符串
def get_string_md5(input_str:str,encoding='utf-8'):
    # 将字符串转换为 bytes 数组
    str_bytes = input_str.encode(encoding)
    # 创建md5 对象
    md5_obj = hashlib.md5()
    md5_obj.update(str_bytes) # 更新内容，传入要转化的字节数组
    md5_hex=md5_obj.hexdigest() # 得到md5 十六进制字符串
    return md5_hex

class KnowledgeDegBaseService(object):
    def __init__(self):
        # 如果文件夹不存在就创建，如果存在就跳过
        os.makedirs(config.persist_directory,exist_ok=True)
        self.chroma= Chroma(
            collection_name=config.collection_name,
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4",dashscope_api_key="sk-eb4a4c7432894818a62a0947b444255d"),
            persist_directory=config.persist_directory,
        )
        self.spliter=RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size, # 分割的每一个文本段的最大长度
            chunk_overlap=config.chunk_overlap, # 连续文本之间的字符重叠数量
            separators=config.separators, # 自然段落划分符合
            length_function=len, # 使用python自带的len函数做长度统计依据
        )

    # 将传入的字符串进行向量化，存入向量数据库
    def upload_by_str(self,data:str,filename):
        md5_hex=get_string_md5(data)
        if check_md5(md5_hex):
            return "[跳过] 内容已经存在于知识库中。"
        # 开始文本分割
        if len(data) > config.max_split_chat_number:
           knowledge_chunks: list[str] =self.spliter.split_text(data)
        else:
            knowledge_chunks: list[str] =[data]

        matadata={
            "source":filename,
            "create_time":datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator":"system"
        }
        # 将内容加载到向量库
        self.chroma.add_texts(
            texts=knowledge_chunks,
            matadatas=[matadata for _ in knowledge_chunks],
        )
        #
        save_md5(md5_hex)
        return "[成功] 内容已经成功写入向量库"

# if __name__ == '__main__':
#     r1= get_string_md5("周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦")
#     r2= get_string_md5("周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦周杰伦")
#     r3= get_string_md5("周杰伦1")
#
#     print(r1,r2,r3)
#
#     print(check_md5("69d4fcd6c1e138764f8115088d3eb00b"))
#
#     save_md5("69d4fcd6c1e138764f8115088d3eb00b")
#
#     print(check_md5("69d4fcd6c1e138764f8115088d3eb00b"))
#     print(check_md5("d4d1e7ce8e0744826fde34efb6955c99"))

if __name__=="__main__":
    service = KnowledgeDegBaseService()
    r=service.upload_by_str("周杰伦","testfile")
    print(r)