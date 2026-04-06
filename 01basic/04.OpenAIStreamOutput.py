from openai import OpenAI

# 创建OpenAI类对象
client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    api_key="sk-test",
    base_url="http://localhost:11434/v1",
)
# 调用模型
messages = [
    {"role":"system","content":"你是一个Python编程专家"},
    {"role":"assistant","content":"我是一个干练的Python编程专家，有什么可以帮您？"},
    {"role": "user", "content": "使用Python输出1-10的数字"}
]
completion = client.chat.completions.create(
    model="qwen3.5:9b",
    messages=messages,
    stream=True  # 开启流式输出
)

# 处理结果
# print(response.choices[0].message.content)
for chunk in completion:
    delta = chunk.choices[0].delta
    print(
        delta.content,
        end=" ", # 每段之间以空格分割
        flush=True # 立即刷新缓冲区
    )


