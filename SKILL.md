---
name: postdoc-hunter-for-me
description: |
  为 Rong Hu 定制的欧洲博后职位智能搜索系统。
  
  覆盖德国、瑞士、荷兰、奥地利、比利时、法国、北欧、英国等欧洲国家。
  
  支持双模式搜索：kimi_search API + web-fetch-markdown 网页抓取。
  
  自动完成：搜索 → 匹配度计算 → 生成报告 → 写入多维表格 → 发送飞书消息
---

# Postdoc Hunter for Me

为 Rong Hu 定制的欧洲博后职位智能搜索系统。

## 背景

- **姓名**: Rong Hu
- **背景**: 湖南大学计算机科学博士在读，科隆大学访学
- **专长**: HPC、GPU计算、稀疏张量、AI系统优化
- **代表作**: TPDS 2024 (BCB-SpTC: Tensor Core加速稀疏张量收缩)

## 🚀 快速开始

### 💡 最佳实践

| 场景 | 推荐模式 | 频率 | 说明 |
|------|---------|------|------|
| **日常抓取** | Web Fetch 模式 | 每天/每两天 | 零成本、实时、稳定，适合监控预设机构 |
| **补充搜索** | Kimi Search API | 每周一次 | 发现新机会、覆盖未预设的来源 |
| **深度搜索** | 整合模式 | 每月一次 | 双模式合并去重，确保不遗漏 |

> **核心原则**：Web Fetch 用于日常监控，API Search 用于探索发现。两者结合，既省钱又全面。

---

### 方式1：纯 Web Fetch 模式（推荐 - 无 API 限制）

```bash
cd postdoc-hunter-for-me/scripts
python3 hunter_web_only.py 30
```

特点：
- ✅ **完全不调用 kimi_search API**（无 rate limit 限制）
- ✅ 抓取 45+ 个欧洲机构职位页面
- ✅ 覆盖德国、瑞士、荷兰、奥地利、比利时、法国、北欧、英国
- ✅ 生成飞书格式报告
- ✅ 支持多维表格写入

**参数说明：**
- `30`: 抓取 URL 数量（建议 20-50，默认 30）

### 方式2：整合搜索（Web Fetch + API）

```bash
cd postdoc-hunter-for-me/scripts
python3 hunter_unified.py
```

特点：
- ✅ 同时使用 web-fetch-markdown 抓取 + kimi_search API
- ⚠️ 可能触发 API rate limit
- ✅ 自动合并去重
- ✅ 生成飞书格式报告

### 方式3：仅 API 搜索

```bash
# 执行 hunter.py 获取查询列表
python3 hunter.py

# 然后使用 kimi_search 工具执行搜索
```

## 📁 目录结构

```
postdoc-hunter-for-me/
├── SKILL.md                          # 使用文档
├── scripts/
│   ├── hunter_web_only.py           # ⭐ 纯 Web Fetch 模式（推荐，无 API 限制）
│   ├── hunter_unified.py            # 整合版（Web Fetch + API）
│   ├── hunter.py                    # API 版（原始）
│   ├── config.py                    # 配置（向后兼容）
│   └── formatter.py                 # 格式化（向后兼容）
├── extractors/                      # 职位提取器模块
│   ├── __init__.py
│   └── job_extractors.py            # EURAXESS, Generic 提取器
├── formatters/                      # 格式化模块
│   ├── __init__.py
│   └── output_formatters.py         # Feishu, Console 格式化
├── utils/                           # 工具模块
│   ├── __init__.py
│   ├── config.py                    # 配置（新位置，含 45+ URL）
│   └── web_fetcher.py               # Web Fetch Markdown 封装
└── references/
    └── examples.md                  # 示例
```

## 🔧 依赖安装

```bash
cd postdoc-hunter-for-me/scripts
pip install -r requirements.txt

# 确保 web-fetch-markdown skill 已安装
ls /root/.openclaw/skills/web-fetch-markdown/scripts/fetch_markdown.py
```

## 🌍 覆盖范围

| 国家/地区 | 主要机构 | 搜索方式 |
|-----------|----------|----------|
| 德国 | FZ Jülich, RWTH Aachen, TU Munich, KIT, MPI | Web Fetch + API |
| 瑞士 | ETH Zurich, EPFL, CSCS | API |
| 荷兰 | CWI Amsterdam, TU Delft, Eindhoven | API |
| 奥地利 | TU Wien | API |
| 比利时 | KU Leuven, imec | API |
| 法国 | INRIA, Paris-Saclay | API |
| 北欧 | DTU (丹麦), KTH (瑞典), NTNU (挪威) | API |
| 英国 | Cambridge, Imperial College | API |

## 📊 搜索配置

### Web Fetch URL 列表

```python
SEARCH_CONFIG["web_fetch_urls"] = [
    {"name": "EURAXESS Germany", "url": "...", "extractor": "euraxess"},
    {"name": "MPI Informatics", "url": "...", "extractor": "generic"},
    {"name": "Humboldt Fellowship", "url": "...", "extractor": "generic"},
    ...
]
```

### Kimi Search 查询列表（28个）

```python
SEARCH_CONFIG["kimi_queries"] = [
    # 德国
    "Germany postdoc HPC GPU CUDA 2026",
    "FZ Juelich postdoc position",
    ...
    # 瑞士
    "Switzerland postdoc HPC GPU ETH Zurich",
    ...
]
```

## 🎯 匹配度计算

| 权重 | 关键词 |
|------|--------|
| +3分 | HPC, GPU, CUDA, Tensor Core, MPI, OpenMP, Sparse Tensor |
| +2分 | Computer Science, Algorithms, Distributed Systems, ML |
| +1分 | Postdoc, Postdoctoral, Researcher |

## 📈 输出格式

### 飞书报告包含
- 职位标题、机构、地点、薪资、截止日期
- 匹配度星级、关键词标签、申请链接
- 背景匹配分析、推荐申请策略

### 多维表格字段

| 职位字段 | 表格字段 | 类型 |
|---------|---------|------|
| title | 职位 | 文本（主键）|
| institution | 机构 | 文本 |
| location | 地点 | 文本 |
| salary | 薪资 | 文本 |
| deadline | 截止日期 | 文本 |
| match_score | 匹配 | 文本（星级）|
| keywords | 关键词 | 文本 |
| url | 链接 | URL |
| requirements | 要求 | 文本 |
| materials | 材料 | 多选 |

**表格链接**: https://ncnx2izzi8lk.feishu.cn/base/P6sfbB0ThazwcqsH9bzcNqBjnag

## 🔄 双模式搜索流程

```
┌─────────────────────────────────────────┐
│         Postdoc Hunter Unified          │
└─────────────────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        ▼                       ▼
┌───────────────┐       ┌───────────────┐
│  Web Fetch    │       │  Kimi Search  │
│  (网页抓取)    │       │  (API搜索)    │
└───────────────┘       └───────────────┘
        │                       │
        ▼                       ▼
┌───────────────┐       ┌───────────────┐
│  Extractors   │       │  API Results  │
│  (职位提取)   │       │  (API结果)    │
└───────────────┘       └───────────────┘
        │                       │
        └───────────┬───────────┘
                    ▼
            ┌───────────────┐
            │  Merge & Dedu │
            │  (合并去重)    │
            └───────────────┘
                    │
                    ▼
            ┌───────────────┐
            │  Formatters   │
            │  (格式化输出)  │
            └───────────────┘
```

## 🛠 技术说明

### Web Fetch Markdown 工作原理

1. **markdown.new/** - Cloudflare 服务，适合静态网站
2. **defuddle.md/** - Cloudflare 备选
3. **r.jina.ai/** - Jina AI Reader，通用方案
4. **Scrapling** - 本地爬虫，处理 JavaScript 网站

### 与单纯 API 搜索的区别

| 特性 | Web Fetch | API Search |
|------|-----------|------------|
| 依赖 | 无需 API Key | 需要 API Key |
| 成本 | 免费 | 消耗 API 额度 |
| 时效性 | 实时 | 基于搜索索引 |
| 适用场景 | 官网直接抓取 | 大范围快速搜索 |

## 📜 更新日志

### v3.0 (2026-03-07)
- ✅ 重新整理目录结构
- ✅ 新增 extractors/ 模块
- ✅ 新增 formatters/ 模块
- ✅ 新增 utils/ 模块
- ✅ 集成 web-fetch-markdown skill
- ✅ 创建整合版 hunter_unified.py
- ✅ 支持双模式搜索（Web Fetch + API）

### v2.0 (2025-02-28)
- ✅ 扩展至欧洲多国
- ✅ 添加多维表格自动写入
- ✅ 添加飞书消息发送

### v1.0 (2025-02-27)
- ✅ 初始版本，专注德国
- ✅ kimi_search API 搜索

## License

MIT License - 为 Rong Hu 定制开发
