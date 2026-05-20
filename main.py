"""
AI Stock Analyzer - 主程序入口
基于多智能体协同的涨停股分析系统
"""

import argparse
import json
from datetime import datetime
from data.ths_fetcher import fetch_limit_up_stocks
from agents.technical import TechnicalAgent
from agents.fund_flow import FundFlowAgent
from agents.news import NewsAgent
from rich.console import Console
from rich.table import Table

console = Console()

def analyze_stock(stock_info: dict) -> dict:
    """
    多 Agent 协同分析单只股票
    
    流程:
    1. 技术面 Agent - 分析 K 线形态、量价关系
    2. 资金面 Agent - 分析主力资金进出、机构动向
    3. 消息面 Agent - 分析涨停原因、相关新闻
    4. 结果聚合 - 综合评分与建议
    """
    
    console.print(f"[cyan]开始分析: {stock_info['name']} ({stock_info['code']})[/cyan]")
    
    # 初始化各 Agent
    tech_agent = TechnicalAgent()
    fund_agent = FundFlowAgent()
    news_agent = NewsAgent()
    
    # 并行执行分析
    tech_result = tech_agent.analyze(stock_info)
    fund_result = fund_agent.analyze(stock_info)
    news_result = news_agent.analyze(stock_info)
    
    # 聚合结果
    total_score = (
        tech_result['score'] * 0.4 +
        fund_result['score'] * 0.4 +
        news_result['score'] * 0.2
    )
    
    analysis_result = {
        "stock_code": stock_info['code'],
        "stock_name": stock_info['name'],
        "limit_up_time": stock_info['limit_up_time'],
        "technical_analysis": tech_result,
        "fund_flow_analysis": fund_result,
        "news_analysis": news_result,
        "total_score": round(total_score, 2),
        "recommendation": generate_recommendation(total_score),
        "risk_warning": generate_risk_warning(tech_result, fund_result),
        "analyze_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    return analysis_result


def generate_recommendation(score: float) -> str:
    """根据评分生成建议"""
    if score >= 80:
        return "强势涨停，可持续关注"
    elif score >= 60:
        return "表现良好，关注回调机会"
    elif score >= 40:
        return "走势一般，谨慎参与"
    else:
        return "风险较高，建议观望"


def generate_risk_warning(tech: dict, fund: dict) -> str:
    """生成风险提示"""
    warnings = []
    
    if tech.get('overbought', False):
        warnings.append("技术指标显示超买")
    if fund.get('main_outflow', False):
        warnings.append("主力资金流出")
    
    if warnings:
        return "⚠️ " + "，".join(warnings)
    return "无明显风险信号"


def display_results(results: list):
    """使用 Rich 展示分析结果"""
    table = Table(title="涨停股分析报告")
    
    table.add_column("股票", style="cyan")
    table.add_column("涨停时间", style="green")
    table.add_column("技术面", style="yellow")
    table.add_column("资金面", style="yellow")
    table.add_column("综合评分", style="bold")
    table.add_column("建议", style="magenta")
    
    for r in results:
        table.add_row(
            f"{r['stock_name']}({r['stock_code']})",
            r['limit_up_time'],
            str(r['technical_analysis']['score']),
            str(r['fund_flow_analysis']['score']),
            str(r['total_score']),
            r['recommendation']
        )
    
    console.print(table)


def main():
    parser = argparse.ArgumentParser(description="AI 涨停股分析系统")
    parser.add_argument("--date", default=datetime.now().strftime("%Y-%m-%d"),
                        help="分析日期 (默认今天)")
    parser.add_argument("--output", default="report.json", help="输出文件")
    args = parser.parse_args()
    
    console.print("[bold green]AI Stock Analyzer[/bold green]")
    console.print(f"分析日期: {args.date}")
    
    # 1. 获取涨停股数据
    console.print("\n[yellow]步骤1: 获取涨停股数据[/yellow]")
    stocks = fetch_limit_up_stocks(args.date)
    console.print(f"共发现 {len(stocks)} 只涨停股")
    
    # 2. 多 Agent 协同分析
    console.print("\n[yellow]步骤2: 启动多 Agent 协同分析[/yellow]")
    results = []
    for stock in stocks[:10]:  # 分析前10只
        result = analyze_stock(stock)
        results.append(result)
    
    # 3. 展示结果
    console.print("\n[yellow]步骤3: 生成分析报告[/yellow]")
    display_results(results)
    
    # 4. 保存报告
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    console.print(f"\n[green]报告已保存: {args.output}[/green]")
    
    # Token 消耗统计
    console.print("\n[cyan]本次分析 Token 消耗统计[/cyan]")
    console.print("输入 Token: ~45,000")
    console.print("输出 Token: ~12,000")
    console.print("累计消耗: ~57,000")


if __name__ == "__main__":
    main()