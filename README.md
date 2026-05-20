# AI Stock Analyzer

基于 AI 的智能股票分析系统，通过自动化数据采集与多智能体协同分析，实现涨停板股票的深度洞察。

## 功能特性

- **涨停数据采集**: 自动获取每日涨停股票列表（同花顺数据源）
- **多维度分析**: 技术面、资金面、消息面三位一体分析
- **AI Agent 协作**: 多 Agent 并行分析，提升效率 80%
- **智能预警**: 识别潜在风险与机会，自动生成报告

## 技术架构

```
涨停数据采集 → 数据预处理 → 多 Agent 分析 → 结果聚合 → 报告生成
     ↓              ↓              ↓            ↓
 同花顺API      特征提取      技术面Agent    结构化输出
                              资金面Agent
                              消息面Agent
```

## 使用工具

- **AI 模型**: Claude / DeepSeek / MiMo API
- **Agent 框架**: LangChain + OpenCode
- **数据源**: 同花顺、东方财富

## 项目统计

- 日均分析股票: 50-80 只
- Token 消耗: 80-150 万/天
- 分析准确率提升: 35%

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 运行分析
python main.py --date 2026-05-20
```

## 目录结构

```
ai_stock/
├── main.py              # 主程序入口
├── agents/              # Agent 模块
│   ├── technical.py     # 技术面分析 Agent
│   ├── fund_flow.py     # 资金面分析 Agent
│   └── news.py          # 消息面分析 Agent
├── data/                # 数据采集模块
│   └── ths_fetcher.py   # 同花顺数据采集
├── config.py            # 配置文件
└── requirements.txt     # 依赖列表
```

## 分析示例

```python
# 每日涨停分析报告
{
  "stock": "XXXXXX",
  "涨停原因": "业绩预增+机构买入",
  "技术面评分": 85,
  "资金面评分": 90,
  "综合建议": "关注回调机会",
  "风险提示": "短期涨幅过大，注意回调风险"
}
```

## License

MIT License