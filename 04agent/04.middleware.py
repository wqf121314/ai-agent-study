from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import before_agent, after_agent, before_model, after_model, wrap_model_call, \
    wrap_tool_call
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool
from langgraph.runtime import Runtime

@tool(description="查询天气，传入城市名称字符串，返回天气信息")
def get_weather(city:str) -> str:
    return f"{city}天气:晴天"

@before_agent
#在agent执行前会调用这个函数并传入start和runtime对象
def log_before_agent(state:AgentState,runtime:Runtime)->None:
    print(f"[before_agent]Agent 启动，并附带{len(state['messages'])}消息")

@after_agent
def log_after_agent(state:AgentState,runtime:Runtime)->None:
    print(f"[after_agent]Agent 结束，并附带{len(state['messages'])}消息")

@before_model
def log_before_model(state:AgentState,runtime:Runtime)->None:
    print(f"[before_model]模型即将调用，并附带{len(state['messages'])}消息")

@after_model
def log_after_model(state:AgentState,runtime:Runtime)->None:
    print(f"[after_model]模型即将结束，并附带{len(state['messages'])}消息")

@wrap_model_call
def model_call_hook(request,handler):
    print("模型调用啦")
    return handler(request)

@wrap_tool_call
def tool_call_hook(request,handler):
    print(f"工具执行:{request.tool_call['name']}")
    print(f"工具执行传入参数:{request.tool_call['args']}")
    return handler(request)

agent=create_agent(
    model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d"),
    tools=[get_weather],
    middleware=[log_before_agent,log_after_agent,
                log_before_model,log_after_model,
                model_call_hook,tool_call_hook],
    system_prompt="你是一个聊天助手，可以回答用户问题。"
)

res_steam=agent.stream(
    {
        "messages":[
            {"role":"user","content":"明天深圳的天气如何？"},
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