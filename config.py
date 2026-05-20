"""
配置文件
"""

import os
from dotenv import load_dotenv

load_dotenv()

# API 配置
API_CONFIG = {
    "deepseek": {
        "base_url": "https://api.deepseek.com/v1",
        "api_key": os.getenv("DEEPSEEK_API_KEY", ""),
        "model": "deepseek-chat"
    },
    "mimo": {
        "base_url": "https://api.xiaomimimo.com/v1",
        "api_key": os.getenv("MIMO_API_KEY", ""),
        "model": "mimo-v2.5-pro"
    },
    "claude": {
        "base_url": "https://api.anthropic.com/v1",
        "api_key": os.getenv("CLAUDE_API_KEY", ""),
        "model": "claude-3.5-sonnet"
    }
}

# 数据源配置
DATA_CONFIG = {
    "ths": {
        "base_url": "https://data.10jqka.com.cn",
        "timeout": 30
    },
    "eastmoney": {
        "base_url": "https://data.eastmoney.com",
        "timeout": 30
    }
}

# Agent 配置
AGENT_CONFIG = {
    "max_concurrent": 3,  # 最大并发 Agent 数量
    "timeout": 60,  # 单次分析超时时间(秒)
    "retry_times": 2,  # 重试次数
}

# 输出配置
OUTPUT_CONFIG = {
    "report_dir": "./reports",
    "log_dir": "./logs",
    "format": "json"  # json / html / markdown
}