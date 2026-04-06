from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
    file_path='./data/stu.csv',
    csv_args={
        "delimiter": ',', # 按照delimiter分割数据
        "quotechar": '"', # 指定带有分隔符文本包围的是单引号还是双引号
        "fieldnames":['a','b','c','d'] # 指定表头数据
    },
    encoding="utf-8",
)

# 批量加载
# documents = loader.load()
# print(documents)
#
# for document in documents:
#     print(document,type(document))

# 懒加载
for document in loader.lazy_load():
    print(document, type(document))


