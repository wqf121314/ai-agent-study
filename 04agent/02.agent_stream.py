from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool

@tool(description="股票价格，传入股票名称，返回字符串信息")
def get_price(name:str) -> str:
    return f"股票{name}的价格是24元"

@tool(description="股票信息，传入股票名称，返回字符串信息")
def get_info(name:str) -> str:
    return f"股票{name}，是一个上市公司。"

agent=create_agent(
    model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d"),
    tools=[get_price,get_info],
    system_prompt="你是一个智能助手，可以回答用户问题。需要告诉我你的思考过程，你为什么调用某个工具"
)

res_steam=agent.stream(
    {
        "messages":[
            {"role":"user","content":"大名企业的股价多少，并介绍下"},
        ]
    },
    stream_mode="values",
)


for chunk in res_steam:
    # print(chunk)

    latest_message=chunk['messages'][-1]
    if latest_message.content:
        print(type(latest_message).__name__, latest_message.content)

    # 'HumanMessage' object has no attribute 'tool_calls' 第一次调用时，没有工具调用
    try:
        if latest_message.tool_calls:
            print(f"工具调用:{[tc["name"] for tc in latest_message.tool_calls]}")
    except AttributeError as e:
        pass
