# 提示词加载工具
from pygments.styles import manni

from utils.config_handler import prompts_config
from utils.path_tool import get_abs_path
from utils.logger_handler import logger


def load_system_prompts():
    try:
        system_prompt_path = get_abs_path(prompts_config["main_prompt_path"])
    except KeyError as e:
        logger.error(f"[system_prompt_path]在yaml配置项中没有找到main_prompt_path")
        raise e
    try:
        return open(system_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[system_prompt_path]解析系统错误,{str(e)}")
        raise e

def load_rag_prompts():
    try:
        rag_prompt_path = get_abs_path(prompts_config["rag_summarize_prompt_path"])
    except KeyError as e:
        logger.error(f"[rag_prompt_path]在yaml配置项中没有找到rag_summarize_prompt_path")
        raise e
    try:
        return open(rag_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[rag_prompt_path]解析RAG提示词错误,{str(e)}")
        raise e

def load_report_prompts():
    try:
        report_prompt_path = get_abs_path(prompts_config["report_prompt_path"])
    except KeyError as e:
        logger.error(f"[report_prompt_path]在yaml配置项中没有找到report_prompt_path")
        raise e
    try:
        return open(report_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[report_prompt_path]解析Report提示词错误,{str(e)}")
        raise e

if __name__ == '__main__':
    # print(load_system_prompts())
    print(load_rag_prompts())
    # print(load_report_prompts())