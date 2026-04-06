import streamlit as st
import config_data as config
from rag import RagService

st.title('智能客服')
st.divider()

# 初始化 rag
if "rag_service" not in st.session_state:
    st.session_state["rag_service"]=RagService()

# 聊天记录
if "message" not in st.session_state:
    st.session_state["message"] = [{"role":"assistant","content":"你好，有什么可以帮你？"}]
for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])

# 用户输入栏
prompt=st.chat_input()

# 在页面输出用户的提问
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role":"user","content":prompt})

    # with st.spinner("AI思考中...."):
    #     res=st.session_state["rag_service"].chain.invoke({"input":prompt},config.session_config)
    #     st.chat_message("assistant").write(res)
    #     st.session_state["message"].append({"role": "assistant", "content": res})

    ai_res_list=[]
    with st.spinner("AI思考中...."):
        res_stream=st.session_state["rag_service"].chain.stream({"input":prompt},config.session_config)
        def capture(generator,cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                yield chunk

        st.chat_message("assistant").write_stream(capture(res_stream,ai_res_list))
        # ["a","b","c"]   "".join(list)  ---> abc
        # ["a","b","c"]   ",".join(list)  ---> a,b,c
        st.session_state["message"].append({"role": "assistant", "content": "".join(ai_res_list)})
