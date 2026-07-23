---
name: karpathy-legal-wiki
description: 基于 Andrej Karpathy（卡帕西）LLM Knowledge Bases 架构的 Obsidian 法律知识库搭建与运维全流程。从下载安装 Obsidian、创建 Vault、配置三层架构（Raw/Wiki/Schema），到日常操作（Ingest 摄入/Query 查询/Lint 健康检查），再到飞轮增长与 Schema 进化。适用于律师、研究者及任何需要将个人知识"编译"为结构化 Wiki 的用户。支持 WorkBuddy / Claude Code / OpenAI Codex / 任何 MCP 兼容 Agent。触发词：Obsidian 知识库、Karpathy Wiki、LLM 知识库、知识编译、法律知识管理、法律人第二大脑。
agent_created: true
---

# Obsidian + Karpathy LLM Wiki 全流程 Skill

> 基于 Andrej Karpathy "LLM Knowledge Bases" Gist（2026.04）的完整实践指南。
> 从零搭建 → 日常操作 → 飞轮增长。适用于法律行业及任何需要知识编译的个人。

## 核心理念（30秒理解）

**编译器比喻**：把 LLM 当成 C 编译器，你的案卷材料当成源代码，Obsidian 当成 IDE。

```
Raw原始材料/  →  [LLM 编译]  →  Wiki知识库/  →  Obsidian（浏览+知识图谱）
  源代码          编译器          可执行文件         可视化前端
```

**一句话**：IMA 让 LLM 更博学（搜到更多东西）。Karpathy Wiki 让 LLM 更深刻（读到的每条知识都是被理解和关联过的）。

## 何时使用此 Skill

- 用户说"搭建 Obsidian 知识库""Karpathy Wiki""LLM 知识库"
- 用户想将案卷材料编译为结构化法律知识
- 用户询问 Obsidian 下载安装、Vault 创建、目录结构设计
- 用户需要 Ingest（摄入）/ Query（查询）/ Lint（健康检查）操作指引
- 用户想了解知识飞轮的持续增长机制

---

## 阶段一：搭建 ✅ 必须（30 分钟）

### 1.1 下载 Obsidian

- 官方下载：https://obsidian.md/download
- macOS/Linux/Windows 均支持
- 版本要求：v1.0+

### 1.2 创建知识库 Vault

```
mkdir ~/WorkBuddy/法律知识库
cd ~/WorkBuddy/法律知识库
mkdir -p Raw原始材料/assets
mkdir -p Wiki知识库/0-Index索引地图
mkdir -p Wiki知识库/Issue争点
mkdir -p Wiki知识库/Regulation法规
mkdir -p Wiki知识库/System系统
```

在 Obsidian 中：左下角 Vault 切换 → Open folder as vault → 选择 `法律知识库/`

### 1.3 初始化必要文件

从 `templates/` 复制以下文件到知识库根目录和 Wiki知识库/：

| 模板文件 | 目标位置 | 用途 |
|---------|---------|------|
| `templates/CLAUDE.md` | 知识库根目录 | AI 编译规则（Schema） |
| `templates/index.md` | Wiki知识库/0-Index索引地图/索引地图.md | 内容索引（地图） |

### 1.4 配置 Obsidian

写入 `.obsidian/app.json`：
```json
{
  "promptDelete": false,
  "attachmentFolderPath": "Raw原始材料/assets",
  "alwaysUpdateLinks": true,
  "newLinkFormat": "shortest"
}
```

写入 `.obsidian/graph.json`：从 `references/graph-config.json` 复制配色方案。

配色含义：
- 🔴 红色 = 一审节点
- 🟢 绿色 = 二审节点
- 🔵 蓝色 = 跨项目法律争点
- 🟡 黄色 = 法规页
- 🟣 紫色 = 对比分析

### 1.5 安装插件（可选）

| 插件 | 用途 | 何时需要 |
|------|------|---------|
| Dataview | 动态查询 wiki 页面 | 页数 > 50 |
| Marp Slides | Markdown 转幻灯片 | 案件汇报 |

### 1.6 Git 版本控制

```bash
cd ~/WorkBuddy/法律知识库
git init
echo ".obsidian/workspace.json\n.DS_Store" > .gitignore
git add -A && git commit -m "init: Karpathy LLM Wiki"
```

---

## 阶段二：首次 Ingest ✅ 必须

### 2.1 挑选首批材料

从案卷中挑选 5-8 份核心文件：
- **必选**：判决书（一审+二审）、起诉状/上诉状、代理词
- **可选**：证据清单（学习起诉证据结构）、结算单（关键事实证据）、参考案例

### 2.2 放入 Raw原始材料/

判决书保留 PDF 原件（完整格式），其他 Word 文件用 python-docx 提取为 Markdown。

文件命名规范：`[项目名]-[文件类型]-[案号].md`

### 2.3 触发 Ingest

对 LLM 说：**"处理新资料"**

LLM 执行流程：
1. 读 CLAUDE.md 理解规则
2. 读 Raw原始材料/ 中所有新文件
3. **列出所有识别到的法律争点清单，提交主编确认**（强制检查点）
4. 主编确认后，在 Wiki知识库/ 生成案例页、争点页
5. 更新索引地图、追加操作日志

### 2.4 检查产出

在 Obsidian 中打开 Wiki知识库/，检查：
- 案例页：裁判结果、争议焦点、被告抗辩是否完整
- 争点页：核心规则是否正确
- 索引地图：是否更新

---

## 阶段三：日常操作 ✅ 核心

### Ingest（摄入新资料）

每次加新材料时触发。频率：每完成一个项目或每增加 5-8 份材料。

**入库决策权在主编**：LLM 列出候选清单 + 入库理由 → 主编确认 → 入库。

### Query（查询）

对 LLM 提问，LLM 沿 [[双向链接]] 在 wiki 中导航回答。

好答案 → **File Back**：LLM 提议归档 → 主编确认 → 写回 Wiki知识库/ 成为永久页面。

### Lint（健康检查）

运行脚本：
```bash
python3 .workbuddy/scripts/lint.py           # 浅层（秒出，零成本）
python3 .workbuddy/scripts/lint.py --deep     # 深层（生成 LLM 审查任务）
```

**频率**：
- 浅层：每次改名后或 Ingest 后
- 深层：每 2-3 个项目或每月一次

**检查项目**：

| 级别 | 检查内容 |
|------|---------|
| P0 | 孤页（0入链）、法条引用核实、裁判金额一致性 |
| P1 | 断链（改名后残留）、被告抗辩全覆盖、法院说理完整性 |
| P2 | 争点引用密度、低密度争点标识、过时标题 |

---

## 阶段四：飞轮增长 ✅ 核心

### 增长逻辑

```
案件 1 → 3个争点页
案件 2 → 1个共享争点 + 2个新争点
案件 N → 每个争点挂 5-8 个案例 → 跨案规则自动浮现
```

**每次 Ingest 不是在加数据，是在提高已有数据的密度。**

### Schema 进化

用了 10 个案件后，你可能发现：
- "案例页应该加一个'对方抗辩理由'字段"
- "争点页应该区分'主流裁判意见'和'少数意见'"

→ 改 CLAUDE.md → 下一次 Ingest 按新规则 → Lint 时批量补全旧页面。

### 知识图谱

点开 Obsidian 左侧栏的知识图谱图标，可以看到：
- 一审/二审判决是两个引力中心
- 跨项目争点围绕它们运行
- 法规页连接在争点页上

---

## 阶段五：V1.5 工程健壮化 🆕 推荐

当知识库达到 2+ 项目、15+ 页面后，应部署以下工程层模块：

### Topic Archive（旧主题归档）

Wiki知识库/ 下创建 `Archive归档/` 目录。超过 N 个月无更新或引用次数 ≤1 的项目自动推荐归档。Lint 脚本输出 `💾 Archive归档/候选`。

归档 ≠ 删除。归档内容仍被 Lint 检查，但不参与每日 Query 的索引扫描。

### Session Capture（会话捕获）

System系统/sessions/ 下自动保存每次 Ingest/Query/File Back 的会话摘要，记录触碰文件和关键决策。下次会话时可 rehydrate 恢复上下文。

用法：`python3 .workbuddy/scripts/session_capture.py <operation> "<summary>"`

### Confidence Scoring（信心评分衰减）

每个 wiki 页面 YAML 增加：
```yaml
reinforcement_count: 1      # 被引用次数
last_cited: 2026-07-23      # 最后引用日期
```

Lint 自动检测：超过 6 个月未引用的页面，信心从 high→medium→low→critical 自动衰减。

### Relation Types（语义关系标注）

YAML 增加 `relations` 字段，标注链接的语义类型：
```yaml
relations:
  - type: contradicts        # 矛盾关系
    target: 案例-xxx
  - type: supports           # 支持关系
    target: 争点-xxx
  - type: contrasts_with     # 对照关系
    target: 案例-xxx
  - type: derives_from       # 派生关系
    target: 争点-xxx
```

---

## 阶段六：V2 远期路线图 📋 规划中（规模触发）

以下模块在知识库达到相应规模时触发，不提前部署：

| 模块 | 触发条件 | 方案 |
|------|---------|------|
| Hybrid Search | wiki > 200 页 | 安装 qmd（BM25+向量混合搜索），替代纯 index.md 导航 |
| Automated Governance | 项目 > 10 个 | nvk/llm-wiki 风格的 auto-ingest/compress/cleanup 钩子 |
| Multi-Agent Adversarial Review | 每次深度 Lint | 多 Agent 对抗审查：Writer→Verifier→Recommender |

---

## 目录规范（双语命名）

知识库根目录：
```
法律知识库/
├── CLAUDE.md              # Schema 规则
├── Raw原始材料/            # 只读，材料库
├── Wiki知识库/             # LLM 编译产物
│   ├── 0-Index索引地图/     # 地图（永远第一个）
│   ├── Issue争点/          # 跨项目法律争点
│   ├── Regulation法规/     # 法条原文
│   ├── System系统/         # 日志
│   └── [项目名]/           # 一个项目一个文件夹
│       ├── 案例-xxx.md
│       ├── 对比-xxx.md
│       └── 来源-xxx.md
└── .workbuddy/scripts/
    └── lint.py            # 健康检查脚本
```

命名规则：`English首字母大写 + 中文`，便于中英文概念对照。

---

## 资源文件

| 文件 | 路径 | 用途 |
|------|------|------|
| CLAUDE.md 模板 | `templates/CLAUDE.md` | 新知识库的 Schema 起点 |
| Index 模板 | `templates/index.md` | 索引地图空白模板 |
| 健康检查脚本 | `scripts/lint.py` | 浅层+深层合并流水线 |
| 图谱配色 | `references/graph-config.json` | Obsidian 知识图谱可视化配置 |

---

## 常见问题

**Q: 知识库文件太多了会乱吗？**
A: 依靠 `0-Index索引地图`（地图）+ `[[双向链接]]` + Obsidian 的知识图谱三种方式导航。

**Q: 原始材料能删吗？**
A: 不能。原始材料是"真相之源"——将来 Lint 时需对原文验证，CLAUDE.md 规则迭代后需重新编译。

**Q: IMA 和 Obsidian 什么关系？**
A: IMA 是搜索引擎（输入端，帮你找材料），Obsidian 是第二大脑（沉淀端，知识持续复利）。

**Q: 健康检查多久跑一次？**
A: 浅层每次 Ingest/改名后；深层每 2-3 个项目或月度。
