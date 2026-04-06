import os
import logging
import sys

from utils.path_tool import get_abs_path
from datetime import datetime

# 日志保存的根目录
LOG_ROOT= get_abs_path("logs")
os.makedirs(LOG_ROOT,exist_ok=True)
# 日志的格式配置
DEFAULT_LOG_FORMAT=logging.Formatter(
    # 时间 - logger 名称 - 级别 - 文件名:行号 - 消息
    # 2026-03-04 13:31:41,240 - zhisaotong_agent.utils.logger_handler - DEBUG - test.py:3 - 这是一条 DEBUG 日志（默认只写入文件）。
    "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s"
)

def get_logger(
        name:str="agent",
        console_level:int=logging.INFO,
        file_level:int=logging.DEBUG,
        log_file=None,
)->logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # 避免重复添加handler
    # 有很多文件都会调用这个logger，一定要注意避免重复添加
    if logger.handlers:
        return logger

    # 控制台的handler
    console_handler=logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(console_handler)

    # 文件Handler
    if not log_file:
        log_file=os.path.join(LOG_ROOT,f"{name}_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler=logging.FileHandler(log_file,encoding="utf-8")
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)
    logger.addHandler(file_handler)

    return logger

# 快捷获取日志器
logger=get_logger()


if __name__ == '__main__':
    logger.info("INFO 日志")
    # 默认的日志级别是INFO，DEBUG不显示
    logger.debug("DEBUG 日志")
    logger.warning("WARN 日志")
    logger.error("ERROR 日志")