# 使用示例

## 完整搜索流程

```python
# 1. 读取配置
from config import SEARCH_CONFIG, BITABLE_CONFIG

# 2. 执行 kimi_search 查询
queries = SEARCH_CONFIG["kimi_queries"]
for query in queries:
    results = kimi_search(query=query, limit=5, include_content=True)
    # 解析结果...

# 3. 计算匹配度并过滤
from hunter import calculate_match_score, parse_search_result
jobs = [parse_search_result(r) for r in results]
high_match_jobs = [j for j in jobs if j.match_score >= 4]

# 4. 生成飞书报告
from formatter import FeishuFormatter
report = FeishuFormatter.format_job_report(high_match_jobs)
message.send(report)

# 5. 写入多维表格
for job in high_match_jobs:
    fields = FeishuFormatter.format_bitable_fields(job)
    feishu_bitable_create_record(
        app_token=BITABLE_CONFIG["app_token"],
        table_id=BITABLE_CONFIG["table_id"],
        fields=fields
    )
```

## 职位数据结构

```python
Job(
    title="PostDoc - Distributed AI for 3D Imaging",
    institution="KIT",
    location="Karlsruhe, Germany",
    url="https://...",
    deadline="March 16, 2026",
    salary="TV-L E13",
    requirements="GPU-based HPC systems...",
    keywords="HPC, GPU, CUDA, AI",
    match_score=5,
    materials=["CV", "Motivation Letter", "Publications"],
    source="kimi_search"
)
```
