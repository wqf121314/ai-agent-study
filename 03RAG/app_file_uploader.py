"""
基于StreamLit完成WEB网页上传服务
StreamLit: 当WEB页面元素发生变化，代码就会重新执行一次

pip install streamlit
"""
import time

import streamlit as st
from knowledeg_base import KnowledgeDegBaseService
# 添加网页标题
st.title("知识库更新服务")

# 文件上传
uploader_file=st.file_uploader(
    "请上传TXT文件",
    type=["TXT"],
    accept_multiple_files=False, # 只接受单个文件上传
)

# 设置streamlit的session
service=KnowledgeDegBaseService()
if "service" not in st.session_state:
    st.session_state["service"]=service
if "counter" not in st.session_state:
    st.session_state["counter"]=0


if uploader_file is not None:
    # 提取文件信息
    file_name=uploader_file.name
    file_type=uploader_file.type
    file_size=uploader_file.size/1024  #KB
    st.subheader(f"文件名:{file_name}")
    st.write(f"格式:{file_type}|大小:{file_size:.2f}KB")

    # 获取文件的内容
    text=uploader_file.getvalue().decode("utf-8") # 返回字节数组
    with st.spinner("载入知识库中。。。"):
        time.sleep(1)
        result=st.session_state["service"].upload_by_str(text,filename=file_name)
        st.session_state["counter"]+=1
        st.write(result)