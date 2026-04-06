from langchain_community.chat_models import ChatTongyi
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_prompt_template=ChatPromptTemplate.from_messages(
    [
        ("system","你是一名流浪诗人，喜欢全国各地到处跑。"),
        MessagesPlaceholder("history"),
        ("human", "再来一首!")
    ]
)
history_data=[
    ("human","给我写一首七言绝句"),
    ("ai","秋风送爽叶纷飞，江水东流日暮归。山色空蒙人独立，月升云淡夜思微。"),
    ("human", "给我写一首江城子的词"),
    ("ai", "江城子·秋思 西风落叶满长堤。水东移，日斜晖。 独倚危楼，目断远山微。万里烟波何处尽，云影淡，雁行稀。天涯游子几时归。梦魂飞，绕乡篱。 往事如烟，空自惹愁眉。明月不知心底事，犹照我，酒醒时。"),
    ("human", "再来一首!"),
    ("ai","江城子·夜泊秦淮 秦淮河畔夜灯辉，水波微，月相随 画舫轻摇，歌尽酒盈卮。两岸楼台人未眠，风送曲，入帘帏。独怜幽梦寄天涯，忆芳菲，叹离违。往事如烟，空自惹情痴。明日扁舟何处去？云渺渺，柳依依。"),
]

model=ChatTongyi(model="qwen-max",api_key="sk-eb4a4c7432894818a62a0947b444255d")

# 组层链，都是Runnable的子类
chain = chat_prompt_template | model

# 通过链去调用invoke
# res=chain.invoke({"history":history_data})
# print(res.content)

# 通过stream 流式输出
for chunk in chain.stream({"history":history_data}):
    print(chunk.content,end="",flush=True)
