#!/usr/bin/env python3
"""
将抓取到的职位数据写入飞书多维表格
"""

import sys
import os
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils import SEARCH_CONFIG, KEYWORDS, BITABLE_CONFIG
from extractors import GenericExtractor, EURAXESSExtractor
from formatters import Job, FeishuFormatter
from utils.web_fetcher import WebFetchMarkdownClient

# 重新运行搜索以获取数据（使用缓存逻辑）
print("🔄 重新获取职位数据...")

web_fetcher = WebFetchMarkdownClient(method='auto')
extractors = {
    'generic': GenericExtractor(KEYWORDS),
    'euraxess': EURAXESSExtractor(KEYWORDS),
}
all_jobs = []

urls_to_fetch = SEARCH_CONFIG["web_fetch_urls"][:25]

for i, url_config in enumerate(urls_to_fetch, 1):
    name = url_config["name"]
    url = url_config["url"]
    extractor_type = url_config.get("extractor", "generic")
    
    print(f"[{i}/25] 📄 {name}")
    
    result = web_fetcher.fetch(url, timeout=45)
    
    if not result.success:
        continue
    
    extractor = extractors.get(extractor_type, extractors['generic'])
    extracted_jobs = extractor.extract(result.content, url)
    
    for ej in extracted_jobs:
        if ej.match_score >= 3:
            job = Job(
                title=ej.title,
                institution=ej.institution,
                location=ej.location,
                url=ej.url,
                deadline=ej.deadline,
                requirements=ej.description,
                keywords=ej.keywords,
                match_score=min(ej.match_score // 3, 5),
                materials=["CV", "Motivation Letter", "Publications"],
                source=f"web-fetch:{name}"
            )
            all_jobs.append(job)

# 去重
seen_urls = set()
unique_jobs = []
for job in all_jobs:
    if job.url not in seen_urls:
        seen_urls.add(job.url)
        unique_jobs.append(job)
unique_jobs.sort(key=lambda x: x.match_score, reverse=True)

print(f"\n✅ 找到 {len(unique_jobs)} 个匹配职位")

# 输出为JSON格式供后续处理
import json
records = []
for job in unique_jobs:
    record = {
        "职位": job.title,
        "机构": job.institution,
        "地点": job.location,
        "薪资": job.salary or "",
        "截止日期": job.deadline or "Open until filled",
        "匹配": job.get_match_stars(),
        "关键词": job.keywords,
        "链接": {"text": "查看详情", "link": job.url},
        "要求": job.requirements[:500] if job.requirements else "",
        "材料": ["CV", "Motivation Letter", "Publications"]
    }
    records.append(record)

# 保存为JSON文件
output_file = "/tmp/job_records.json"
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"💾 数据已保存: {output_file}")
print(f"📊 共 {len(records)} 条记录")

# 输出配置信息
print(f"\n📝 飞书表格配置:")
print(f"   App Token: {BITABLE_CONFIG['app_token']}")
print(f"   Table ID: {BITABLE_CONFIG['table_id']}")
