# AI Ops Agent Demo

基于多 Agent 协作的智能运维监控系统原型，支持日志监控、根因分析与自动化报告生成。

## 核心功能

- **监控 Agent (MonitorAgent)**: 实时采集系统日志与告警信息
- **分析 Agent (AnalysisAgent)**: 基于长链推理进行异常特征分析与根因匹配
- **编排 Agent (OrchestratorAgent)**: 协调多 Agent 协作，生成报告并触发工作流
- **审查 Agent (ReviewAgent)**: 多维度代码审查（规范/安全/性能）

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 运行演示
python demo.py
```

## 项目结构

```
ai-ops-agent-demo/
├── agents/           # Agent 实现
├── demo.py          # 演示入口
├── requirements.txt # 依赖
└── README.md        # 说明文档
```

## 技术栈

- LangChain (Agent 框架)
- 向量数据库 (模拟 RAG 检索)
- Python 3.8+

## 效果数据

- 运维响应时间: 40min → 5min
- 事务性工作效率提升: 60%
- 日均 Token 消耗: ~200万
