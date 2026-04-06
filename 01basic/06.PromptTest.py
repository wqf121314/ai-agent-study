from tkinter.scrolledtext import example

from openai import OpenAI
# QWen
# client = OpenAI(
#     # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
#     api_key="sk-eb4a4c7432894818a62a0947b444255d",
#     base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
# )
# Ollama
client = OpenAI(
    # 如果没有配置环境变量，请用阿里云百炼API Key替换：api_key="sk-xxx"
    api_key="sk-test",
    base_url="http://localhost:11434/v1",
)

examples_data={
"新闻报道":"描述金融市场动态、政策变化、市场波动等新闻性内容",
"公司公告":"公司发布的关于业务活动、收购、合作等公告信息",
"财务公告":"涉及公司财务状况、资产负债表、现金流等财务数据的内容",
"分析师报告":"分析行业趋势、投资机会、市场预测等分析性内容"
}
examples_type=["新闻报道","公司公告","财务公告","分析师报告"]
questions=[
    "今日,央行发布公告宣布降低利率,以刺激经济增长。这一降息举措将影响贷款利率,并在未来几个季度内对金融市场产生影响。",
    "ABC公司今日发布公告称,已成功完成对XYZ公司股权的收购交易。本次交易是ABC公司在扩大业务范围、加强市场竞争力方面的重要举措。据悉,此次收购将进一步巩固ABC公司在行业中的地位,并为未来业务发展提供更广阔的发展空间。详情请见公司官方网站公告栏",
    "公司资产负债表显示,公司偿债能力强劲,现金流充足,为未来投资和扩张提供了坚实的财务基础。",
    "最新的分析报告指出,可再生能源行业预计将在未来几年经历持续增长,投资者应该关注这一领域的投资机会",
    "基于主流的LangChain技术从大模型提示词到实战项目"
]

messages = [
    {"role":"system","content":"你是一个专业的金融文本分类助手。你的任务是对给定的金融文本分类为[新闻报道,公司公告,财务公告,分析师报告], 不清楚的分类为:不清楚的分类"},
]
for key,value in examples_data.items():
    messages.append({"role":"user","content":value})
    messages.append({"role":"assistant","content":key})

# 向模型提问
for q in questions:
    response = client.chat.completions.create(
        model="qwen3.5:9b",
        # model="gemma3n:e4b",
        # model="qwen3-max",
        messages=messages+[{"role":"user","content": f"按照示例，回答这段文本的分类类别：{q}"}],
    )
    # 处理结果
    print(response.choices[0].message.content)


