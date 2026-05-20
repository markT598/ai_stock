"""
资金面分析 Agent
分析主力资金、机构动向、游资行为
"""

from typing import Dict


class FundFlowAgent:
    """资金面分析智能体"""
    
    def __init__(self):
        self.name = "FundFlowAgent"
        self.model = "mimo-v2.5"
    
    def analyze(self, stock_info: Dict) -> Dict:
        """
        资金面分析
        
        分析维度:
        1. 主力资金 - 净流入还是净流出
        2. 机构动向 - 是否有机构席位
        3. 游资行为 - 是否有知名游资介入
        4. 成交额 - 资金参与规模
        
        Returns:
            资金面评分和分析结论
        """
        
        # 模拟资金数据
        amount = stock_info.get('amount', 0)
        
        # 根据成交额判断资金规模
        if amount > 3_000_000_000:  # 30亿以上
            fund_level = "大资金参与，机构可能性高"
            fund_score = 90
        elif amount > 1_000_000_000:  # 10亿以上
            fund_level = "中等资金，关注后续"
            fund_score = 75
        else:
            fund_level = "小资金，游资主导"
            fund_score = 60
        
        # 模拟主力资金流向分析
        main_net_inflow = amount * 0.3  # 假设主力净流入30%
        main_outflow = main_net_inflow < 0
        
        # 根据涨停原因判断机构参与
        reason = stock_info.get('limit_up_reason', '')
        if '机构' in reason:
            institution_status = "有机构席位参与"
            institution_score = 95
        else:
            institution_status = "暂无机构明显参与"
            institution_score = 60
        
        # 综合评分
        total_score = (fund_score * 0.4 + institution_score * 0.6)
        
        return {
            "agent": self.name,
            "score": round(total_score, 2),
            "fund_level": fund_level,
            "institution_analysis": institution_status,
            "main_outflow": main_outflow,
            "net_inflow_estimate": f"+{amount * 0.3 / 1_000_000:.0f}万",
            "summary": f"资金面评分 {total_score:.0f} 分，{fund_level}",
            "tokens_used": 8000  # 模拟 token 消耗
        }


if __name__ == "__main__":
    agent = FundFlowAgent()
    test_stock = {
        "code": "300059",
        "name": "东方财富",
        "limit_up_time": "10:12:38",
        "amount": 2890000000,
        "limit_up_reason": "券商板块异动"
    }
    result = agent.analyze(test_stock)
    print(result)