#!/usr/bin/env python3
"""
Session Capture (V1.5 — 来自 nvk/llm-wiki)
每次 Ingest/Query/File Back/Lint 后自动生成会话摘要，
存入 Wiki知识库/System系统/sessions/
下次会话开始时可 rehydrate 恢复上下文。
"""

import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
SESSIONS_DIR = PROJECT_ROOT / "Wiki知识库/System系统/sessions"

def capture(operation: str, summary: str, files_touched: list = None, decisions: list = None):
    """生成会话摘要文件"""
    SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
    
    now = datetime.now()
    filename = now.strftime("%Y-%m-%d_%H%M") + f"_{operation}.md"
    path = SESSIONS_DIR / filename
    
    content = f"""# Session: {operation}
> {now.strftime('%Y-%m-%d %H:%M')}

## 摘要
{summary}

## 触碰文件
"""
    if files_touched:
        for f in files_touched:
            content += f"- {f}\n"
    else:
        content += "- (无)\n"
    
    content += f"""
## 关键决策
"""
    if decisions:
        for d in decisions:
            content += f"- {d}\n"
    else:
        content += "- (本次无关键决策)\n"
    
    content += f"""
---
*自动生成于 Session Capture V1.5*
"""
    
    path.write_text(content)
    return str(path)

if __name__ == "__main__":
    op = sys.argv[1] if len(sys.argv) > 1 else "manual"
    summary = sys.argv[2] if len(sys.argv) > 2 else ""
    print(capture(op, summary))
