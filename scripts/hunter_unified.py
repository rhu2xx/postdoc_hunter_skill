#!/usr/bin/env python3
"""
Postdoc Hunter - 整合版主搜索脚本
支持 kimi_search API + web-fetch-markdown 双重搜索
"""

import sys
import os
import time
from pathlib import Path
from typing import List, Dict, Optional

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils import (
    WebFetchMarkdownClient, FetchResult,
    USER_PROFILE, SEARCH_CONFIG, KEYWORDS,
    BITABLE_CONFIG, FEISHU_CONFIG
)
from extractors import GenericExtractor, EURAXESSExtractor, JobExtracted
from formatters import Job, FeishuFormatter, ConsoleFormatter


class UnifiedJobSearcher:
    """
    整合搜索器
    同时支持 kimi_search API 和 web-fetch-markdown
    """
    
    def __init__(self):
        self.web_fetcher = WebFetchMarkdownClient(method='auto')
        self.extractors = {
            'generic': GenericExtractor(KEYWORDS),
            'euraxess': EURAXESSExtractor(KEYWORDS),
        }
        self.all_jobs: List[Job] = []
        self.api_jobs: List[Job] = []
        self.web_jobs: List[Job] = []
    
    def search_with_web_fetch(self, max_urls: int = 5) -> List[Job]:
        """
        使用 web-fetch-markdown 抓取网页搜索
        
        Args:
            max_urls: 最多抓取的 URL 数量
        """
        print("\n" + "="*70)
        print("🌐 阶段 1: Web Fetch Markdown 网页抓取")
        print("="*70)
        
        urls_to_fetch = SEARCH_CONFIG["web_fetch_urls"][:max_urls]
        jobs = []
        
        for i, url_config in enumerate(urls_to_fetch, 1):
            name = url_config["name"]
            url = url_config["url"]
            extractor_type = url_config.get("extractor", "generic")
            
            print(f"\n[{i}/{len(urls_to_fetch)}] 📄 {name}")
            print(f"      URL: {url[:60]}...")
            
            # 抓取网页
            result = self.web_fetcher.fetch(url, timeout=45)
            
            if not result.success:
                print(f"      ❌ 抓取失败: {result.error[:50]}")
                continue
            
            print(f"      ✅ 成功 (方法: {result.method_used})")
            
            # 提取职位
            extractor = self.extractors.get(extractor_type, self.extractors['generic'])
            extracted_jobs = extractor.extract(result.content, url)
            
            # 转换为 Job 对象
            for ej in extracted_jobs:
                if ej.match_score >= 3:  # 只保留匹配度较高的
                    job = Job(
                        title=ej.title,
                        institution=ej.institution,
                        location=ej.location,
                        url=ej.url,
                        deadline=ej.deadline,
                        requirements=ej.description,  # 使用 requirements 存储描述
                        keywords=ej.keywords,
                        match_score=min(ej.match_score // 3, 5),
                        materials=["CV", "Motivation Letter", "Publications"],
                        source=f"web-fetch:{name}"
                    )
                    jobs.append(job)
            
            print(f"      📊 提取 {len(extracted_jobs)} 个职位，保留 {len([j for j in extracted_jobs if j.match_score >= 3])} 个")
            
            # 延迟，避免请求过快
            if i < len(urls_to_fetch):
                delay = SEARCH_CONFIG.get("web_fetch_delay", 2.0)
                print(f"      ⏱️  等待 {delay} 秒...")
                time.sleep(delay)
        
        self.web_jobs = jobs
        print(f"\n✅ Web Fetch 完成: 共找到 {len(jobs)} 个职位")
        return jobs
    
    def search_with_api(self, max_queries: int = 10) -> List[Job]:
        """
        使用 kimi_search API 搜索
        
        Args:
            max_queries: 最多执行的查询数量
        """
        print("\n" + "="*70)
        print("🔍 阶段 2: Kimi Search API 搜索")
        print("="*70)
        
        queries = SEARCH_CONFIG["kimi_queries"][:max_queries]
        
        print(f"\n准备执行 {len(queries)} 个搜索查询...")
        print("(API 搜索需要外部调用 kimi_search 工具)")
        
        # 返回查询列表，由外部执行
        return queries
    
    def merge_jobs(self) -> List[Job]:
        """合并并去重职位"""
        print("\n" + "="*70)
        print("🔄 阶段 3: 合并与去重")
        print("="*70)
        
        # 合并所有职位
        all_jobs = self.web_jobs + self.api_jobs
        
        # 去重（基于 URL）
        seen_urls = set()
        unique_jobs = []
        
        for job in all_jobs:
            if job.url not in seen_urls:
                seen_urls.add(job.url)
                unique_jobs.append(job)
        
        # 按匹配分数排序
        unique_jobs.sort(key=lambda x: x.match_score, reverse=True)
        
        self.all_jobs = unique_jobs
        print(f"\n✅ 合并完成:")
        print(f"   - Web Fetch: {len(self.web_jobs)} 个")
        print(f"   - API Search: {len(self.api_jobs)} 个")
        print(f"   - 去重后: {len(unique_jobs)} 个")
        
        return unique_jobs
    
    def generate_report(self) -> str:
        """生成搜索报告"""
        return FeishuFormatter.format_job_report(self.all_jobs, USER_PROFILE)
    
    def save_report(self, filename: str = None) -> str:
        """保存报告到文件"""
        if not filename:
            from datetime import datetime
            filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
        
        report_dir = Path(__file__).parent / "reports"
        report_dir.mkdir(exist_ok=True)
        
        filepath = report_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(self.generate_report())
        
        print(f"\n💾 报告已保存: {filepath}")
        return str(filepath)


def main():
    """主函数"""
    searcher = UnifiedJobSearcher()
    
    ConsoleFormatter.print_search_header(
        len(SEARCH_CONFIG["kimi_queries"]) + len(SEARCH_CONFIG["web_fetch_urls"])
    )
    
    # 阶段 1: Web Fetch
    web_jobs = searcher.search_with_web_fetch(max_urls=5)
    
    # 阶段 2: API Search (返回查询列表)
    api_queries = searcher.search_with_api(max_queries=10)
    
    print(f"\n📋 API 搜索查询列表:")
    for i, query in enumerate(api_queries, 1):
        print(f"   {i}. {query}")
    
    print("\n" + "="*70)
    print("⚠️ 注意: API 搜索需要单独执行 kimi_search 工具")
    print("="*70)
    
    # 如果只有 web fetch 的结果，直接生成报告
    if web_jobs:
        searcher.all_jobs = web_jobs
        report = searcher.generate_report()
        print("\n" + report)
        searcher.save_report()
    
    return searcher


if __name__ == "__main__":
    searcher = main()
