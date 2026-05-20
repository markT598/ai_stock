"""
消息面分析 Agent
分析涨停原因、相关新闻、市场情绪
"""

from typing import Dict
import re


class NewsAgent:
    """消息面分析智能体"""
    
    def __init__(self):
        self.name = "NewsAgent"
        self.model = "claude-3.5"
    
    def analyze(self, stock_info: Dict) -> Dict:
        """
        消息面分析
        
        分析维度:
        1. 涨停原因 - 是否有实质性利好
        2. 板块联动 - 是否有板块效应
        3. 市场情绪 - 热点持续性判断
        4. 风险因素 - 是否有潜在利空
        
        Returns:
            消息面评分和分析结论
        """
        
        reason = stock_info.get('limit_up_reason', '')
        
        # 涨停原因评分
        reason_keywords = {
            '业绩预增': 90,
            '机构买入': 85,
            '政策利好': 80,
            'AI概念': 75,
            '板块异动': 70,
            '消费复苏': 65,
            '重组预期': 60,
            '概念炒作': 50,
        }
        
        reason_score = 60  # 默认分数
        matched_reason = '其他原因'
        
        for keyword, score in reason_keywords.items():
            if keyword in reason:
                reason_score = score
                matched_reason = keyword
                break
        
        # 热点持续性判断
        hot_topics = ['AI', '新能源', '半导体', '医药', '军工']
        is_hot_topic = any(topic in reason for topic in hot_topics)
        
        if is_hot_topic:
            sustainability = "热点持续性较强"
            sustainability_score = 80
        else:
            sustainability = "热点持续性待观察"
            sustainability_score = 60
        
        # 综合评分
        total_score = (reason_score * 0.6 + sustainability_score * 0.4)
        
        # 风险提示
        risks = []
        if '概念' in reason:
            risks.append("概念炒作风险")
        if total_score < 60:
            risks.append("消息面支撑不足")
        
        return {
            "agent": self.name,
            "score": round(total_score, 2),
            "matched_reason": matched_reason,
            "sustainability": sustainability,
            "is_hot_topic": is_hot_topic,
            "risks": risks if risks else ["无明显风险"],
            "summary": f"消息面评分 {total_score:.0f} 分，涨停原因: {matched_reason}",
            "tokens_used": 5000  # 模拟 token 消耗
        }


if __name__ == "__main__":
    agent = NewsAgent()
    test_stock = {
        "code": "002415",
        "name": "海康威视",
        "limit_up_time": "13:45:15",
        "limit_up_reason": "AI概念+安防需求"
    }
    result = agent.analyze(test_stock)
    print(result)