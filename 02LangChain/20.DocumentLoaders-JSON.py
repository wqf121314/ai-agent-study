# pip install jq
from langchain_community.document_loaders import JSONLoader

loader = JSONLoader(
    file_path='./data/stu.json',
    # jq_schema='.other.addr', # 单独抽取某个字段
    jq_schema='.', # 抽取全部
    text_content=False, # 抽取的内容不是字符串
)
document=loader.load()
print(document)


loader = JSONLoader(
    file_path='./data/stus.json',
    jq_schema='.[].name', # 单独抽取某个字段
    # jq_schema='.', # 抽取全部
    text_content=False # 抽取的内容不是字符串
)
document=loader.load()
print(document)


loader = JSONLoader(
    file_path='./data/stu_line.json',
    jq_schema='.name', # 单独抽取某个字段
    # jq_schema='.',
    text_content=False, # 抽取的内容不是字符串
    json_lines=True  # 这是一个json lines 文件，每一行都是独立的json
)
document=loader.load()
print(document)
