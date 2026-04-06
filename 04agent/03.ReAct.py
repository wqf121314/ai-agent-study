# ReAct是一种工作范式，
# 思考：分析需求，考虑下一步
# 行动：工具调用获取信息
# 观察：分析获取的信息
# 思考->行动->观察->再思考->行动->观察.... ->结束
# LangChain的Agent对象就是按照ReAct方式运行

from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool

@tool(description="获取体重，返回整数，单位kg")
def get_weight() -> int:
    return 90

@tool(description="获取身高，返回整数，单位cm")
def get_height() -> int:
    return 172

agent=create_agent(
    model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d"),
    tools=[get_weight,get_height],
    system_prompt="你是一个严格遵循ReAct框架的智能体，必须按照[思考->行动->观察->再思考]的流程解决问题。"
                  "每轮仅能思考并调用1个工具，禁止单次调用多个工具。"
                  "需要告诉我你的思考过程，工具调用的原因，按照思考、行动、观察三个结构告诉我。"
)

res_steam=agent.stream(
    {
        "messages":[
            {"role":"user","content":"计算我的BMI"},
        ]
    },
    stream_mode="values",
)

for chunk in res_steam:
    latest_message=chunk['messages'][-1]
    if latest_message.content:
        print(type(latest_message).__name__, latest_message.content)

    try:
        if latest_message.tool_calls:
            print(f"工具调用:{[tc["name"] for tc in latest_message.tool_calls]}")
    except AttributeError as e:
        pass