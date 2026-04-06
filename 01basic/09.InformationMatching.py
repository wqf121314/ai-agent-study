from openai import OpenAI

# 定义示例数据（Few-Shot 示例）
examples_data = {
    "是":[("公司ABC发布了季度财报,显示盈利增长。","财报披露,公司ABC利润上升"),("公司ITCAST发布了年度财报，显示盈利大幅上涨","财报披露，公司ITCAST更赚钱了")],
    "不是":[("黄金价格下跌,投资者抛售。","外汇市场交易额创下新高"),("央行降息，刺激经济增长","新能源技术的创新。")]
}

# 定义需要抽取信息的问题列表
questions = [
    ("利率上升,影响房地产市场。","高利率对房地产有一定冲击。"),
    ("油价大幅下跌,能源公司面临挑战。", "未来智能城市的建设趋势愈发明显。"),
    ("股票市场今日大涨,投资者乐观。", "持续上涨的市场让投资者感到满意。"),
]

# Ollama
client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    api_key="sk-eb4a4c7432894818a62a0947b444255d",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# 构建消息列表
messages = []
# 添加系统提示
messages.append({
    "role": "system",
    "content": f"你帮我完成文本匹配，我给你2个句子，被[]包围，你判断他们是否匹配，回答是或者不是,参考下面的示例。"
})

# few-shot
for key,value in examples_data.items():
    for t in value:
        messages.append({"role": "user", "content": f"句子1:[{t[0]}]，句子2:{t[1]}"})
        messages.append({"role":"assistant","content":key})

# print(messages)

# 向模型提问
for q in questions:
    response=client.chat.completions.create(
        model="qwen3-max",
        messages=messages+[{"role": "user", "content": f"按照上述的示例，回答这2个句子，句子1:[{q[0]}],句子2:[{q[1]}]"}],
    )
    print(response.choices[0].message.content)
