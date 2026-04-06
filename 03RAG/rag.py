from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, format_document, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda

import config_data as config
from file_history_store import get_history
from vector_stores import VectorStoreService


def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)
    return prompt

class RagService(object):
    def __init__(self):
        self.vector_service=VectorStoreService(
            embedding=DashScopeEmbeddings(
                model=config.embedding_model_name,
                dashscope_api_key=config.api_key
            )
        )
        self.prompt_template=ChatPromptTemplate.from_messages(
            [
                ("system", "以我提供的已知参考资料为主，简介和专业的回答用户问题。参考资料:{context}"),
                ("system", "并且提供的用户的对话历史记录如下："),
                MessagesPlaceholder("chat_history"),
                ("user", "请回答用户提问:{input}")
            ]
        )
        self.chat_model=ChatTongyi(model=config.chat_model_name,api_key=config.api_key)
        self.chain=self.__get_chain()

    # 获取最终执行链
    def __get_chain(self):
        retriever=self.vector_service.get_retriever()

        def format_document(docs:list[Document]):
            if not docs:
                return "无相关参考资料"
            formatted_str=""
            for doc in docs:
                formatted_str+=f"文档片段:{doc.page_content}\n 文档元数据:{doc.metadata}\n\n"
            return formatted_str

        def format_for_retriever(value):
            print("format_for_retriever------",value)
            # {'input': ['小明体重180斤，给我尺码推荐'], 'chat_history': []}
            # return value
            return value["input"]

        def format_for_prompt_template(value):
            print("format_for_prompt_template------",value)
            # {'input': {'input': '小明体重180斤，给我尺码推荐', 'chat_history': []}, 'context': '文档片段:服装尺码推荐指南\n\n一、尺码对照表\n1. 上衣尺码（T恤、衬衫、外套等）\n   - XS：胸围 88-92cm，适合身高 155-160cm\n   - S：胸围 92-96cm，适合身高 160-165cm\n   - M：胸围 96-100cm，适合身高 165-170cm\n   - L：胸围 100-104cm，适合身高 170-175cm\n   - XL：胸围 104-108cm，适合身高 175-180cm\n   - XXL：胸围 108-112cm，适合身高 180-185cm\n\n2. 下装尺码（裤子、裙子等）\n   - XS：腰围 64-68cm，臀围 84-88cm\n   - S：腰围 68-72cm，臀围 88-92cm\n   - M：腰围 72-76cm，臀围 92-96cm\n   - L：腰围 76-80cm，臀围 96-100cm\n   - XL：腰围 80-84cm，臀围 100-104cm\n   - XXL：腰围 84-88cm，臀围 104-108cm\n\n3. 鞋码对照\n   - 中国码：35-44码\n   - 欧洲码：36-45码\n   - 美国码：5-11码\n   - 英国码：3-9码\n\n二、选购建议\n1. 测量方法\n   - 胸围：水平测量胸部最丰满处一周\n   - 腰围：水平测量腰部最细处一周\n   - 臀围：水平测量臀部最丰满处一周\n   - 肩宽：从左肩端点量至右肩端点\n   - 衣长：从肩颈点垂直量至所需长度\n\n2. 尺码选择原则\n   - 如果您的测量值在两个尺码之间，建议选择较大尺码\n   - 喜欢宽松风格的可以选择大1-2个尺码\n   - 喜欢修身风格的可以选择正常尺码或小1个尺码\n   - 不同品牌可能存在尺码差异，建议参考具体品牌的尺码表\n\n3. 特殊体型建议\n   - 偏瘦体型：可选择小1个尺码或修身版型\n   - 标准体型：按测量值选择对应尺码\n   - 偏胖体型：建议选择大1个尺码，注意肩宽和胸围\n   - 高个子：注意衣长和袖长是否合适\n   - 矮个子：可选择短款或定制长度\n\n三、常见问题\n1. 为什么不同品牌尺码不一样？\n   - 各品牌采用不同的尺码标准\n   - 版型设计理念不同（修身、宽松等）\n   - 建议以实际测量数据为准\n 文档元数据:{}\n\n文档片段:三、常见问题\n1. 为什么不同品牌尺码不一样？\n   - 各品牌采用不同的尺码标准\n   - 版型设计理念不同（修身、宽松等）\n   - 建议以实际测量数据为准\n\n2. 网购如何选择尺码？\n   - 仔细查看商品详情页的尺码表\n   - 参考其他买家的评价和尺码建议\n   - 如有疑问，可咨询客服获取专业建议\n\n3. 尺码不合适怎么办？\n   - 支持7天无理由退换货\n   - 可联系客服协助处理换货事宜\n   - 建议保留原包装和吊牌\n 文档元数据:{}\n\n文档片段:服装颜色选择指南\n\n一、颜色分类\n1. 基础色系\n   - 黑色：经典百搭，显瘦，适合正式场合\n   - 白色：清爽干净，适合春夏，百搭性强\n   - 灰色：中性色，优雅低调，适合职场\n   - 米色/卡其色：温柔自然，适合日常休闲\n   - 海军蓝：经典稳重，适合商务场合\n\n2. 暖色系\n   - 红色：热情活力，适合节日和特殊场合\n   - 橙色：温暖明亮，适合秋冬季节\n   - 黄色：明亮活泼，适合春夏，提亮肤色\n   - 粉色：温柔甜美，适合约会和日常\n   - 棕色：大地色系，稳重自然，适合秋冬\n\n3. 冷色系\n   - 蓝色：冷静沉稳，适合职场和日常\n   - 绿色：清新自然，适合春夏，显白\n   - 紫色：神秘优雅，适合特殊场合\n   - 青色：清爽淡雅，适合春夏季节\n\n二、肤色搭配建议\n1. 白皙肤色\n   - 适合：几乎所有颜色\n   - 推荐：粉色、蓝色、绿色、紫色等明亮色系\n   - 避免：过于苍白的颜色，可能显得没有气色\n\n2. 偏黄肤色\n   - 适合：蓝色、绿色、紫色等冷色系\n   - 推荐：深蓝、墨绿、酒红等深色\n   - 避免：黄色、橙色、荧光色，可能显得更黄\n\n3. 偏黑肤色\n   - 适合：亮色、纯色，如白色、红色、蓝色\n   - 推荐：鲜艳的颜色，如亮红、亮蓝、亮绿\n   - 避免：暗沉的颜色，如深棕、深灰\n\n4. 健康小麦色\n   - 适合：暖色系和大地色系\n   - 推荐：橙色、棕色、卡其色、米色\n   - 避免：过于鲜艳的冷色系\n\n三、场合搭配\n1. 职场/商务\n   - 推荐：黑色、灰色、海军蓝、白色\n   - 搭配：经典色系，体现专业和稳重\n   - 避免：过于鲜艳或花哨的颜色\n\n2. 日常休闲\n   - 推荐：米色、卡其色、浅蓝、浅灰\n   - 搭配：舒适自然的颜色，轻松随意\n   - 选择：可根据个人喜好选择\n\n3. 约会/聚会\n   - 推荐：粉色、红色、紫色、亮色系\n   - 搭配：温柔或活泼的颜色，展现个性\n   - 注意：根据场合的正式程度选择\n\n4. 运动/户外\n   - 推荐：亮色系，如橙色、黄色、亮蓝\n   - 搭配：鲜艳的颜色，提高可见度\n   - 功能：考虑安全性和功能性\n 文档元数据:{}\n\n文档片段:4. 运动/户外\n   - 推荐：亮色系，如橙色、黄色、亮蓝\n   - 搭配：鲜艳的颜色，提高可见度\n   - 功能：考虑安全性和功能性\n\n四、季节搭配\n1. 春季\n   - 推荐：粉色、浅蓝、浅绿、米色、白色\n   - 特点：清新淡雅，充满生机\n   - 搭配：浅色系为主，点缀亮色\n\n2. 夏季\n   - 推荐：白色、浅蓝、浅绿、黄色、粉色\n   - 特点：清爽明亮，视觉降温\n   - 搭配：浅色和亮色，避免深色吸热\n\n3. 秋季\n   - 推荐：棕色、橙色、卡其色、酒红、深绿\n   - 特点：温暖沉稳，大地色系\n   - 搭配：暖色系，呼应季节氛围\n\n4. 冬季\n   - 推荐：黑色、深蓝、深灰、酒红、深绿\n   - 特点：深沉稳重，经典色系\n   - 搭配：深色为主，可点缀亮色配饰\n\n五、颜色搭配原则\n1. 基础搭配\n   - 同色系搭配：同一颜色的不同深浅\n   - 邻近色搭配：色环上相邻的颜色\n   - 对比色搭配：色环上相对的颜色（需谨慎）\n\n2. 经典配色\n   - 黑白配：经典永恒，适合正式场合\n   - 蓝白配：清新自然，适合春夏\n   - 红黑配：经典时尚，适合特殊场合\n   - 灰粉配：温柔优雅，适合日常\n\n3. 三色原则\n   - 全身颜色不超过三种\n   - 主色、辅色、点缀色合理分配\n   - 保持整体协调统一\n\n六、颜色心理学\n1. 颜色给人的感觉\n   - 红色：热情、活力、自信\n   - 蓝色：冷静、稳重、信任\n   - 绿色：自然、平和、希望\n   - 黄色：快乐、乐观、创造力\n   - 黑色：神秘、优雅、权威\n   - 白色：纯洁、简洁、清新\n   - 粉色：温柔、甜美、浪漫\n   - 紫色：神秘、优雅、创造力\n\n2. 根据心情选择\n   - 想要活力：选择红色、橙色、黄色\n   - 想要平静：选择蓝色、绿色、灰色\n   - 想要自信：选择黑色、深蓝、红色\n   - 想要温柔：选择粉色、米色、浅色系\n\n七、常见问题\n1. 如何选择适合自己的颜色？\n   - 了解自己的肤色类型\n   - 尝试不同颜色，观察效果\n   - 参考专业色彩顾问建议\n   - 考虑个人喜好和风格\n\n2. 如何搭配多种颜色？\n   - 遵循三色原则\n   - 使用基础色作为主色\n   - 用亮色作为点缀\n   - 保持整体协调\n 文档元数据:{}\n\n'}
            # 需要返回{input,context,chat_history}
            new_value={}
            new_value["input"]=value["input"]["input"]
            new_value["context"]=value["context"]
            new_value["chat_history"]=value["input"]["chat_history"]
            return new_value

        chain=(
            {
                "input":RunnablePassthrough(),
                "context":RunnableLambda(format_for_retriever)|retriever|format_document
            } | RunnableLambda(format_for_prompt_template)|self.prompt_template| print_prompt | self.chat_model | StrOutputParser()
        )

        conversation_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",  # 用户输入在模版中的占位符
            history_messages_key="chat_history",  # 用户输入在历史模版中的占位符
        )

        return conversation_chain

if __name__=="__main__":
    # session_id 配置
    session_config={
        "configurable":{
            "session_id":"user_001"
        }
    }
    res=RagService().chain.invoke({"input":"羽绒服怎么保养"},session_config)
    print(res)