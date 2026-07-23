# karpathy-legal-wiki

> 基于 Andrej Karpathy "LLM Knowledge Bases" 架构的法律知识库 Agent Skill。
> 30 分钟从零搭建，为法律人设计：双语命名、双层体系、争点系统、一键健康检查。

## 快速开始（30 秒）

```bash
# 1. 下载 Obsidian：https://obsidian.md/download
# 2. 解压本 Skill 包，对 AI 说：
"搭建法律知识库"

# 3. 对 AI 说：
"处理新资料"
```

## 为什么选这个

| 对比 | IMA | 北大法宝 | karpathy-legal-wiki |
|------|-----|---------|-------------------|
| 跨案复用 | ❌ 碎片检索 | ❌ 每次从零 | ✅ 争点系统自动积累 |
| 数据安全 | 云端 | 云端 | ✅ 本地文件，Git 版本控制 |
| AI 理解深度 | 碎片拼答案 | 关键词匹配 | ✅ 编译后知识密度高 3-5× |
| 主编可控 | ❌ 黑盒 | ❌ 无 | ✅ CLAUDE.md 规则完全透明 |
| 入门门槛 | 低 | 低 | ✅ 30 分钟（有 Skill） |

## 包含什么

| 文件 | 用途 |
|------|------|
| `SKILL.md` | 六阶段路线图（搭建→Ingest→日常→飞轮→健壮化→远期） |
| `templates/CLAUDE.md` | AI 编译规则模板——双层体系、6种页面类型、8条硬性规则 |
| `templates/index.md` | 索引地图空白模板 |
| `scripts/lint.py` | 统一健康检查流水线（浅层秒出 + 深层 LLM 审查） |
| `scripts/session_capture.py` | 每次操作自动存档，会话上下文可恢复 |
| `references/graph-config.json` | Obsidian 知识图谱配色方案 |

## 核心改造（vs 原版 Karpathy）

- 🀄 **双语命名**：Raw原始材料/、Wiki知识库/、Issue争点/——English+中文对照
- 📁 **项目化组织**：一案一文件夹，公共区共享争点和法规
- ⚖️ **双层体系**：法院案由标签 + 实质法律争点，解决"案由≠法律实质"
- 🗺️ **路线图内置**：六阶段，每完成一个下一阶段自动可见
- 🩺 **健康检查自动化**：一条命令，浅层秒出 + 深层语义审查

## 知识库目录结构

```
法律知识库/
├── Raw原始材料/         只读——判决书、代理词、法条
├── Wiki知识库/          LLM 编译产物
│   ├── 0-Index索引地图/   总目录
│   ├── Issue争点/       跨项目法律争点
│   ├── Regulation法规/   法条原文
│   └── [项目名]/        一案一文件夹
└── CLAUDE.md           AI 工作手册
```

## 路线图

- ✅ 阶段一-四：搭建 · Ingest · 日常 · 飞轮
- 🆕 阶段五：Archive · Session Capture · Confidence Decay · Relations
- 📋 阶段六：混合搜索（>200页）· 自动化治理 · 多 Agent 对抗

## Showcase

配图 HTML：`法律人的第二大脑-Karpathy-LLM-Wiki完全实践指南.html`
（7 页卡片式，可直接截图发小红书/公众号）

## 支持平台

WorkBuddy · Claude Code · OpenAI Codex · 任何支持 Skill 规范的 Agent

---

*基于 Andrej Karpathy "LLM Knowledge Bases" Gist (2026.04)*
*Skill 已脱敏，可直接分发使用*
