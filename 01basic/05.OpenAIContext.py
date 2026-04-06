from openai import OpenAI

# 创建OpenAI类对象
client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    api_key="sk-test",
    base_url="http://localhost:11434/v1",
)
# 调用模型
messages = [
    {"role":"system","content":"你是一个AI助理"},
    {"role": "user", "content": "小明有50块钱，2条狗"},
    {"role":"assistant","content":"好的"},
    {"role": "user", "content": "小花有10块钱，1只猫和1只狗"},
    {"role": "assistant", "content": "好的"},
    {"role": "user", "content": "他们一共有多少钱，几种宠物？"},
]
completion = client.chat.completions.create(
    # model="gemma3n:e4b",
    model="qwen3.5:9b",
    messages=messages,
    stream=True  # 开启流式输出
)

# 处理结果
for chunk in completion:
    delta = chunk.choices[0].delta
    print(
        delta.content,
        end="", # 每段之间以空格分割
        flush=True # 立即刷新缓冲区
    )


