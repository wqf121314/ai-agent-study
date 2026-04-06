# pip install pypdf
from langchain_community.document_loaders import PyPDFLoader

loader=PyPDFLoader(
    file_path="./data/sample.pdf",
    # mode="page", # 默认按照page 来生成document对象
    mode="single", # 不管有多少页，只返回1个document对象
    # password=""  # 如果pdf有密码的话，就使用这个参数
)

i=0
for doc in loader.lazy_load():
    i+=1
    print(i,doc)

