from openai import OpenAI

# 创建OpenAI类对象
client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    api_key="sk-eb4a4c7432894818a62a0947b444255d",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
# 调用模型
messages = [
    {"role":"system","content":"你是一个Python编程专家，且不说废话。"},
    {"role":"assistant","content":"我是一个干练的Python编程专家，有什么可以帮您？"},
    {"role": "user", "content": "使用Python输出1-10的数字"}
]
response = client.chat.completions.create(
    model="deepseek-v3",
    messages=messages,
)

# 处理结果
print(response.choices[0].message.content)