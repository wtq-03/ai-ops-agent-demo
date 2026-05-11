"""监控 Agent - 实时采集日志与告警"""

from datetime import datetime
from typing import List, Dict


class MonitorAgent:
    """监控 Agent - 实时采集系统日志与告警信息"""
    
    def __init__(self):
        self.name = "MonitorAgent"
        self.alert_count = 0
    
    def collect_logs(self) -> List[Dict]:
        """采集系统日志"""
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [{self.name}] 正在采集服务器日志...")
        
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
