# pip install langchain_text_splitters
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader=TextLoader(
    "./data/python.txt",
    "utf-8"
)

doc=loader.load()
print(type(doc),doc)
print(len(doc))

# 文档分割
splitter=RecursiveCharacterTextSplitter(
    chunk_size=500, # 分段最大字符数
    chunk_overlap=50, # 分段之间允许的重叠字符数
    separators=["\n\n","\n"],
    length_function=len,
)
splitter_docs= splitter.split_documents(doc)
print(type(splitter_docs),splitter_docs)
print(len(splitter_docs))
for doc in splitter_docs:
    print("-"*10)
    print(doc.page_content)
    print("-"*10)