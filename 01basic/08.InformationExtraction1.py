# 定义需要抽取的信息字段（Schema）
import json
from http.client import responses

from openai import OpenAI

schema = ['期数', '中奖号码', '一等奖']

# 定义示例数据（Few-Shot 示例）
examples_data = [
    {
        "content": "2025年第100期,开好红球22 21 06 01 03 11 篮球 07,一等奖中奖为2注。",
        "answers": {
            "期数": "2025100",
            "中奖号码": [1, 3, 6, 11, 21, 22, 7],
            "一等奖": "2注"
        }
    },
    {
        "content": "2025101期,有3注1等奖,10注2等奖,开号篮球11,中奖红球3、5、7、11、12、16。",
        "answers": {
            "期数": "2025101",
            "中奖号码": [3, 5, 7, 11, 12, 16, 11],
            "一等奖": "3注"
        }
    }
]

# 定义需要抽取信息的问题列表
questions = [
    "2025年第102期,开好红球05 12 18 23 28 33 篮球 09,一等奖中奖为5注。",
    "2025103期,有1注1等奖,20注2等奖,开号篮球15,中奖红球2、8、14、19、25、30。",
    "2025年第104期,开好红球01 07 13 20 26 31 篮球 04,一等奖中奖为0注。"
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
    "content": f"你帮我完成信息抽取,我给你句子,你抽取{schema}信息,"
               f"提取规则：\n"
               f"1. 期数：提取年份和期号，格式为YYYYNNN（如'2025年第100期'提取为'2025100'，'2025101期'提取为'2025101'）\n"
               f"2. 中奖号码：提取所有红球号码（按升序排列）和篮球号码，篮球号码放在最后。如果篮球号码与红球号码重复，也要包含在列表中。\n"
               f"3. 一等奖：提取一等奖的中奖注数，格式为'数字+注'（如'2注'、'3注'）\n\n"
               f"按JSON字符串输出,如果某些信息不存在,用'原文未提及'来表示,参考下面的示例。"
})

# few-shot
for example in examples_data:
    messages.append({"role": "user", "content": example["content"]})
    messages.append({"role":"assistant","content":json.dumps(example["answers"],ensure_ascii=False)})

# 向模型提问
for q in questions:
    response=client.chat.completions.create(
        model="qwen3-max",
        messages=messages+[{"role": "user", "content": f"按照上述的示例，现在抽取这个句子的信息：{q}"}],
    )
    print(response.choices[0].message.content)
