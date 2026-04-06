# 在文件中存储回话历史消息
import os,json
from typing import Sequence
from langchain_community.chat_models import ChatTongyi
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_to_dict, messages_from_dict
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory


# message_to_dict: 单个消息对象(BaseMessage) -> 字典
# messages_from_dict:[字典，字典，字典] -> [消息，消息，消息]
class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, session_id, storage_path):
        self.session_id = session_id  # 会话的session_id
        self.storage_path = storage_path # 不同会话id的存储文件路径
        # 完整的文件路径
        self.file_path=os.path.join(self.storage_path,self.session_id)
        # 确保文件夹是存在的
        os.makedirs(os.path.dirname(self.file_path),exist_ok=True)

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        # Sequence 序列，类似 list
        all_messages= list(self.messages) # 已有的消息列表
        all_messages.extend(messages) # 将新的和已有的融合成一个list

        # 将数据同步写入本地文件
        # 类对象写入文件是二进制的，可以将BaseMessage 转换为字典（使用json存储）
        # new_messages=[]
        # for message in all_messages:
        #     d=message_to_dict(message)
        #     new_messages.append(d)
        new_messages= [message_to_dict(messages) for messages in all_messages]
        with open(self.file_path,"w",encoding="utf-8") as f:
            json.dump(new_messages,f)

    @property
    def messages(self) -> list[BaseMessage]:
        # 当前文件内：list[字典]
        try:
            with open(self.file_path,"r",encoding="utf-8") as f:
                messages_data= json.load(f) # 返回值：list[字典]
                return messages_from_dict(messages_data) # 转换为消息
        except FileNotFoundError:
            return []

    def clear(self) -> None:
        with open(self.file_path,"w",encoding="utf-8") as f:
            json.dump([],f)


model=ChatTongyi(model="qwen3-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")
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
def get_history(session_id):
    return FileChatMessageHistory(session_id,"./chat_history")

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

