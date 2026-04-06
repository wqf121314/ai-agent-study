# 在内存中存储回话历史消息
from langchain_community.chat_models import ChatTongyi
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory

model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")
# prompt=PromptTemplate.from_template(
#     "你需要根据会话历史回应用户问题，"
#     "对话历史:{chat_history}, 用户提问:{input},"
#     "请回答"
# )
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","你需要根据会话历史回应用户问题。对话历史："),
        MessagesPlaceholder("chat_history"),
        ("human","请回答提问的问题：{input}")
    ]
)

str_parser=StrOutputParser()
def print_prompt(full_prompt):
    print("---->>>",full_prompt.to_string(),"<<<----")
    return full_prompt

base_chain=prompt|print_prompt|model|str_parser

# 创建新的链，对原有链增强功能：自动附加历史消息
store={}
def get_history(session_id):
    if session_id not in store:
        store[session_id]=InMemoryChatMessageHistory()
    return store[session_id]

conversation_chain= RunnableWithMessageHistory(
    base_chain, # 原有的chain
    get_history, # 通过回话Id获取 In MemoryChatMessageHistory对象
    input_messages_key="input",  # 用户输入在模版中的占位符
    history_messages_key="chat_history", # 用户输入在历史模版中的占位符
)

if __name__=="__main__":
    # 添加LangChain的配置，给当前程序添加session_id
    session_config = {"configurable": {"session_id": "user_001"}}
    res1 = conversation_chain.invoke({"input": "小明有2个猫"}, session_config)
    print(res1)

    res2 = conversation_chain.invoke({"input": "小花有1个狗"}, session_config)
    print(res2)

    res3 = conversation_chain.invoke({"input": "总共有几个宠物"}, session_config)
    print(res3)

