from langchain_community.llms.tongyi import Tongyi
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate

example_template=PromptTemplate.from_template("单词:{word}, 反义词:{antonym}")
example_data=[
    {"word":"大","antonym":"小"},
    {"word": "上", "antonym": "下"}
]

few_shot_template=FewShotPromptTemplate(
    example_prompt=example_template, #示例数据的模版
    examples=example_data, # 示例的数据(注入动态数据)，list内套字典
    prefix="告诉我单词的反义词，我提供的示例如下:", # 示例之前的提示词
    suffix="基于我提供的示例，告诉我: {input_word}的反义词是？",  # 示例之后的提示词
    input_variables=["input_word"]  # 声明在前缀或后缀中需要注入的变量名
)

prompt_text=few_shot_template.invoke(input={"input_word":"长"}).to_string()
print(prompt_text)


model=Tongyi(model="qwen-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")
res=model.invoke(input=prompt_text)
print(res)

# 执行链条
chain= few_shot_template | model
res=chain.invoke(input={"input_word":"天"})
print(res)