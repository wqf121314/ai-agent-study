import hashlib
import os
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, TextLoader


# 获取文件的md5字符串
def get_file_md5_hex(file_path:str):
    if not os.path.exists(file_path):
        logger.error(f"File {file_path} does not exist")
        return None

    if not os.path.isfile(file_path):
        logger.error(f"File {file_path} is not a file")
        return None
    md5_obj=hashlib.md5()
    chunk_size=4096 # 文件4kb分片，避免文件过大
    try:
        with open(file_path,'rb') as f: # 二进制读取
            """
            chunk = f.read(chunk_size)
            while chunk:
                chunk = f.read(chunk_size)
                md5_obj.update(chunk)
            """
            while chunk:=f.read(chunk_size):
                md5_obj.update(chunk)
            md5_hex=md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"计算文件{file_path} md5 error. {str(e)}")
    return None

# 返回文件夹内的文件列表（允许的文件后缀）
def listdir_with_allowed_type(path:str, allow_type:tuple[str]):
    file_list=[]
    if not os.path.isdir(path):
        logger.error(f"[listdir_with_allowed_type] {path} is not a directory")
        return allow_type 

    for f in os.listdir(path):
        if f.endswith(allow_type):
            file_list.append(os.path.join(path,f))

    return tuple(file_list)

def pdf_loader(file_path:str,password=None) -> list[Document]:
    return PyPDFLoader(file_path,password=password).load()

def text_loader(file_path:str) -> list[Document]:
    return TextLoader(file_path).load()


