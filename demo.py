#!/usr/bin/env python3
"""
AI Ops Agent Demo - 多 Agent 协作的智能运维监控系统

演示功能：
1. 监控 Agent: 采集服务器日志与告警
2. 分析 Agent: 长链推理 + RAG 根因匹配
3. 编排 Agent: 生成报告并推送
4. 审查 Agent: 多维度代码审查
"""

import time
import random
from datetime import datetime
from typing import List, Dict


class MonitorAgent:
    """监控 Agent - 实时采集日志与告警"""
    
    def __init__(self):
        self.name = "MonitorAgent"
        self.alert_count = 0
    
    def collect_logs(self) -> List[Dict]:
        """采集系统日志"""
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 正在采集服务器日志...")
        time.sleep(0.5)
        
        logs = [
            {"timestamp": "2026-05-11 14:23:01", "level": "ERROR", "source": "nginx", "msg": "upstream timed out"},
            {"timestamp": "2026-05-11 14:23:03", "level": "ERROR", "source": "mysql", "msg": "connection pool exhausted"},
            {"timestamp": "2026-05-11 14:23:05", "level": "WARN", "source": "redis", "msg": "memory usage > 80%"},
        ]
        
        self.alert_count = len(logs)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 采集完成: 检测到 {self.alert_count} 条异常日志")
        for log in logs:
            print(f"  [{log['level']}] {log['source']}: {log['msg']}")
        return logs


class AnalysisAgent:
    """分析 Agent - 长链推理 + RAG 根因匹配"""
    
    def __init__(self):
        self.name = "AnalysisAgent"
        self.knowledge_base = [
            {"case": "nginx upstream timeout + mysql connection exhausted", "root_cause": "后端服务响应缓慢导致连接堆积", "solution": "扩容 + 优化慢查询"},
            {"case": "redis memory high", "root_cause": "缓存未设置过期时间", "solution": "配置 TTL + 清理冷数据"},
        ]
    
    def analyze(self, logs: List[Dict]) -> Dict:
        """基于长链推理进行根因分析"""
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 开始长链推理分析...")
        
        # 模拟推理步骤
        steps = ["特征提取", "模式匹配", "关联分析", "根因定位"]
        for step in steps:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 推理阶段: {step}...")
            time.sleep(0.3)
        
        # RAG 检索
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 正在检索运维知识库 (RAG)...")
        time.sleep(0.4)
        
        # 匹配结果
        root_cause = "后端服务响应缓慢导致数据库连接池耗尽，进而引发 Nginx upstream 超时"
        confidence = 0.92
        
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 分析完成: 根因={root_cause}")
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 置信度: {confidence:.0%}")
        
        return {
            "root_cause": root_cause,
            "confidence": confidence,
            "matched_case": self.knowledge_base[0]
        }


class OrchestratorAgent:
    """编排 Agent - 协调多 Agent 并生成报告"""
    
    def __init__(self):
        self.name = "OrchestratorAgent"
    
    def generate_report(self, analysis_result: Dict) -> str:
        """生成故障排查报告"""
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 开始生成故障排查报告...")
        time.sleep(0.5)
        
        report = f"""
========================================
故障排查报告 (自动生成)
========================================
生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
----------------------------------------
【故障摘要】
检测到 3 条异常日志，涉及 Nginx、MySQL、Redis 三个服务

【根因分析】
{analysis_result['root_cause']}
置信度: {analysis_result['confidence']:.0%}

【匹配案例】
历史案例: {analysis_result['matched_case']['case']}
解决方案: {analysis_result['matched_case']['solution']}

【建议措施】
1. 扩容后端服务实例
2. 优化 MySQL 慢查询
3. 设置 Redis key TTL
----------------------------------------
【通知】报告已推送至飞书群 | 工单已创建: WO-20260511-001
========================================
"""
        print(report)
        return report
    
    def trigger_workflow(self):
        """触发后续工作流"""
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 触发工单流转: WO-20260511-001")
        time.sleep(0.3)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 通知已发送至飞书群")


class ReviewAgent:
    """审查 Agent - 多维度代码审查"""
    
    def __init__(self):
        self.name = "ReviewAgent"
        self.reviewers = ["规范检查", "安全扫描", "性能评估"]
    
    def review(self) -> Dict:
        """多 Agent 并行审查"""
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 启动多维度代码审查...")
        
        results = {}
        for reviewer in self.reviewers:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] [{reviewer}] 审查中...")
            time.sleep(0.3)
            results[reviewer] = {"issues": random.randint(0, 3), "passed": True}
        
        # 汇总报告
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 审查汇总:")
        for reviewer, result in results.items():
            print(f"  [{reviewer}] 发现问题: {result['issues']} 个 | 状态: {'通过' if result['passed'] else '需修复'}")
        
        return results


def run_demo():
    """运行完整演示流程"""
    print("=" * 50)
    print("AI Ops Agent Demo - 多 Agent 协作演示")
    print("=" * 50)
    
    start_time = time.time()
    
    # Step 1: 监控采集
    monitor = MonitorAgent()
    logs = monitor.collect_logs()
    
    # Step 2: 根因分析
    analyzer = AnalysisAgent()
    analysis = analyzer.analyze(logs)
    
    # Step 3: 报告生成与通知
    orchestrator = OrchestratorAgent()
    report = orchestrator.generate_report(analysis)
    orchestrator.trigger_workflow()
    
    # Step 4: 代码审查
    reviewer = ReviewAgent()
    review_results = reviewer.review()
    
    # 统计
    elapsed = time.time() - start_time
    print(f"\n{'=' * 50}")
    print(f"演示完成! 耗时: {elapsed:.2f}秒")
    print(f"Token 消耗估算: ~{(elapsed * 10000):.0f}")
    print("=" * 50)


if __name__ == "__main__":
    run_demo()
