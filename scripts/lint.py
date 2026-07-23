#!/usr/bin/env python3
"""
LLM Wiki 健康检查 (V1.5 — Topic Archive + Confidence Decay + Session Capture)
"""

import re, os, sys, json
from pathlib import Path
from datetime import datetime, date

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
WIKI_ROOT = PROJECT_ROOT / "Wiki知识库"
ARCHIVE_ROOT = WIKI_ROOT / "Archive归档"
IGNORE_DIRS = {"System系统", "0-Index索引地图", ".obsidian", "Archive归档"}
IGNORE_DIRS_SCAN = {"System系统", "0-Index索引地图", ".obsidian"}

def scan():
    pages = {}
    
    for root, dirs, files in os.walk(WIKI_ROOT):
        if "Archive归档" in root:
            continue
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS_SCAN]
        for f in files:
            if not f.endswith(".md"): continue
            path = Path(root) / f
            rel = str(path.relative_to(WIKI_ROOT)).replace(".md", "")
            try:
                content = path.read_text()
            except: continue
            
            title = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            title = title.group(1) if title else f
            
            wikilinks = re.findall(r'\[\[([^\]]+)\]\]', content)
            related = []
            rm = re.search(r'related:\s*\n((?:\s+-.+\n)*)', content)
            if rm:
                for line in rm.group(1).strip().split('\n'):
                    r = line.strip().lstrip('- ')
                    if r: related.append(r)
            
            # V1.5: 提取信心评分字段
            conf = re.search(r'confidence:\s*(\w+)', content)
            conf_val = conf.group(1) if conf else "medium"
            reinf = re.search(r'reinforcement_count:\s*(\d+)', content)
            reinf_val = int(reinf.group(1)) if reinf else 1
            cited = re.search(r'last_cited:\s*(\d{4}-\d{2}-\d{2})', content)
            cited_val = cited.group(1) if cited else None
            
            pages[rel] = {
                "title": title, "related": related, "wikilinks": wikilinks,
                "path": str(path),
                "confidence": conf_val,
                "reinforcement": reinf_val,
                "last_cited": cited_val,
                "type": re.search(r'type:\s*(\w+)', content)
            }
    
    # P0: 孤页
    inbound = {p: [] for p in pages}
    for p, info in pages.items():
        refs = info["related"] + info["wikilinks"]
        for ref in refs:
            rc = ref.split("|")[0].split("#")[0]
            for p2 in pages:
                if rc in p2 or p2.endswith(rc):
                    inbound[p2].append(p); break
    
    orphans = sorted([p for p in pages if len(inbound[p]) == 0])
    
    # P1: 断链
    broken = []
    for p, info in pages.items():
        for ref in info["related"]:
            rc = ref.split("|")[0].split("#")[0]
            if not any(rc in p2 or p2.endswith(rc) for p2 in pages):
                if any(o in rc for o in ["案由/","法规/","知识库/","Concept案由"]):
                    broken.append((info["title"], rc))
    
    # P1: 旧标题
    old_titles = [(p, info["title"]) for p, info in pages.items()
                  if info["title"].startswith("案由：") or info["title"].startswith("案由-")]
    
    # P2: 密度
    density = {}
    for p, info in pages.items():
        if "Issue争点" in p:
            density[info["title"]] = len(inbound[p])
    
    # V1.5 P2: 信心衰减检测
    decay_warnings = []
    today = date.today()
    six_months = today.replace(month=today.month-6) if today.month > 6 else today.replace(year=today.year-1, month=today.month+6)
    for p, info in pages.items():
        if info["last_cited"]:
            try:
                cited_date = date.fromisoformat(info["last_cited"])
                if cited_date < six_months:
                    old_conf = info["confidence"]
                    new_conf = {"high":"medium","medium":"low","low":"critical"}.get(old_conf, old_conf)
                    decay_warnings.append((info["title"], old_conf, new_conf, info["last_cited"]))
            except: pass
    
    # V1.5 P2: 归档候选
    archive_candidates = []
    for p, info in pages.items():
        if info["reinforcement"] <= 1 and "Issue争点" not in p:
            if info["confidence"] == "low" or (info["last_cited"] and info["last_cited"] < str(today.replace(year=today.year-1))):
                archive_candidates.append((info["title"], info["reinforcement"], info["confidence"]))
    
    # 深度审查任务
    deep_tasks = []
    for p, info in pages.items():
        if info["type"] and "case" in str(info["type"].group(1)):
            deep_tasks.append({
                "target": info["title"], "path": info["path"],
                "checks": [
                    "裁判金额与原始判决书是否一致",
                    "被告抗辩是否全部覆盖",
                    "法条引用编号是否准确",
                    "案由标签是否正确"
                ]
            })
    
    return {
        "total": len(pages), "orphans": orphans, "broken": broken,
        "old_titles": old_titles, "density": density,
        "decay_warnings": decay_warnings, "archive_candidates": archive_candidates,
        "deep_tasks": deep_tasks, "pages": pages
    }

def report_shallow(result):
    print(f"📊 总页数: {result['total']} | 孤页: {len(result['orphans'])}")
    
    if result["orphans"]:
        print("\n=== P0: 孤页 ===")
        for p in result["orphans"]:
            print(f"  ❌ {result['pages'][p]['title']}")
    
    if result["broken"]:
        print("\n=== P1: 断链 ===")
        for title, link in result["broken"]:
            print(f"  ⚠️ {title} → {link}")
    else:
        print("  ✅ 无断链")
    
    if result["old_titles"]:
        print("\n=== P1: 过时标题 ===")
        for p, title in result["old_titles"]:
            print(f"  ⚠️ {title}")
    else:
        print("  ✅ 无过时标题")
    
    # V1.5: 信心衰减
    if result["decay_warnings"]:
        print(f"\n=== P2: 信心衰减 (V2遗忘曲线) ===")
        for title, old_c, new_c, last in result["decay_warnings"]:
            print(f"  ⚠️ {title}: {old_c}→{new_c} (最后引用:{last})")
    
    # V1.5: 归档候选
    if result["archive_candidates"]:
        print(f"\n=== P2: 归档候选 (V1.5 Topic Archive) ===")
        for title, reinf, conf in result["archive_candidates"]:
            print(f"  💾 {title} (引用:{reinf}次, 信心:{conf}) → Archive归档/候选")
    
    print("\n=== P2: 争点引用密度 ===")
    for title, count in sorted(result["density"].items(), key=lambda x: -x[1]):
        bar = "█" * min(count, 10)
        print(f"  {count}例 {bar} {title}")

def generate_deep_prompt(result):
    return f"""# LLM Wiki 深度审查任务
> 生成：{datetime.now().strftime('%Y-%m-%d %H:%M')} | 共 {len(result['deep_tasks'])} 案例页

""" + "\n".join([
    f"### {i+1}. {t['target']}\n**文件**：{t['path']}\n" + "\n".join([f"- [ ] {c}" for c in t['checks']]) + "\n"
    for i, t in enumerate(result['deep_tasks'])
]) + "\n## 执行指引\n逐项验证，输出 ✅ 通过 / ⚠️ 需修正（附具体内容）。不需要修正的项目不输出。"

if __name__ == "__main__":
    r = scan()
    if "--deep" in sys.argv:
        report_shallow(r)
        print("\n" + "="*60 + "\n📋 深度审查任务\n" + "="*60)
        print(generate_deep_prompt(r))
    elif "--tasks" in sys.argv:
        print(generate_deep_prompt(r))
    else:
        report_shallow(r)
        print(f"\n💡 深度审查：python3 .workbuddy/scripts/lint.py --deep")
