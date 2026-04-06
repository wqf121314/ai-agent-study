from typing import Callable

from langchain.agents import AgentState
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt, ModelRequest
from langchain.tools.tool_node import ToolCallRequest
from langchain_core.messages import ToolMessage
from langgraph.runtime import Runtime
from langgraph.types import Command
from utils.logger_handler import logger
from utils.prompt_loader import load_report_prompts, load_system_prompts


# 工具执行的监控
@wrap_tool_call
def monitor_tool(
        # 请求的数据封装
        request: ToolCallRequest,
        # 执行的函数本身
        handler: Callable[[ToolCallRequest], ToolMessage|Command],
)->ToolMessage|Command:
    logger.info(f"[monitor_tool]执行工具：{request.tool_call['name']}")
    logger.info(f"[monitor_tool]传入参数：{request.tool_call['args']}")

    try:
        result = handler(request)
        logger.info(f"[monitor_tool]工具{request.tool_call['name']}调用成功")

        # 当发现调用fill_context_for_report，就设置report为True，让report_prompt_switch切换提示词
        if request.tool_call['name']=='fill_context_for_report':
            request.runtime.context["report"]=True

        return result
    except Exception as e:
        logger.error(f"[monitor_tool]工具{request.tool_call['name']}调用失败，原因:{str(e)}")
        raise e

# 在模型执行前输出日志
@before_model
def log_before_model(
        state: AgentState, # 整个Agent智能体中的状态记录
        runtime: Runtime,  # 记录整个执行过程中的上下文信息
):
    logger.info(f"[log_before_model]即将调用模型，带有{len(state['messages'])}条消息")
    logger.debug(f"[log_before_model] {type(state['messages'][-1]).__name__}| {state['messages'][-1].content.strip()}")
    return None

# 动态切换提示词\
# 在 main_prompt中有：
# 4. 【报告生成强约束】 若明确判断用户核心需求为生成 / 查询个人使用报告，需严格遵循「获取用户 ID→获取报告月份→调用 fill_context_for_report 工具→调用 fetch_external_data 工具」的固定执行流程，fill_context_for_report 为报告生成的必调用前置工具，未调用该工具禁止执行后续的 fetch_external_data 工具调用及报告生成操作。
@dynamic_prompt  # 每一次在生成提示词之前，调用此函数
def report_prompt_switch(request:ModelRequest):
    is_report= request.runtime.context.get("report", False)
    if is_report:
        # 是报告生成场景，返回报告生成提示词内容
        return load_report_prompts()

    return load_system_prompts()