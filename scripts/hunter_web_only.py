#!/usr/bin/env python3
"""
Postdoc Hunter - 纯 Web Fetch 版
完全使用网页抓取，不调用 kimi_search API（避免 rate limit）

使用方法:
    python3 hunter_web_only.py [max_urls]

参数:
    max_urls: 最多抓取的 URL 数量（默认：30，建议值：20-50）
"""

import sys
import os
import time
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime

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


class WebOnlyJobSearcher:
    """
    纯 Web Fetch 职位搜索器
    完全依赖网页抓取，不使用任何 API
    """
    
    def __init__(self):
        self.web_fetcher = WebFetchMarkdownClient(method='auto')
        self.extractors = {
            'generic': GenericExtractor(KEYWORDS),
            'euraxess': EURAXESSExtractor(KEYWORDS),
        }
        self.all_jobs: List[Job] = []
        self.stats = {
            'urls_total': 0,
            'urls_success': 0,
            'urls_failed': 0,
            'jobs_extracted': 0,
            'jobs_filtered': 0,
            'start_time': None,
            'end_time': None,
        }
    
    def search(self, max_urls: int = 30) -> List[Job]:
        """
        执行纯 Web Fetch 搜索
        
        Args:
            max_urls: 最多抓取的 URL 数量
        """
        self.stats['start_time'] = datetime.now()
        
        print("\n" + "="*70)
        print("🌐 Postdoc Hunter - 纯 Web Fetch 模式")
        print("="*70)
        print(f"\n📝 说明: 本模式完全不调用 kimi_search API，仅通过网页抓取获取职位")
        print(f"🌍 覆盖范围: 德国、瑞士、荷兰、奥地利、比利时、法国、北欧、英国")
        print(f"⏱️  预计耗时: {max_urls * 3} 秒（含 {SEARCH_CONFIG.get('web_fetch_delay', 2.0)} 秒间隔）")
        print("="*70)
        
        urls_to_fetch = SEARCH_CONFIG["web_fetch_urls"][:max_urls]
        self.stats['urls_total'] = len(urls_to_fetch)
        
        for i, url_config in enumerate(urls_to_fetch, 1):
            name = url_config["name"]
            url = url_config["url"]
            extractor_type = url_config.get("extractor", "generic")
            
            print(f"\n[{i}/{len(urls_to_fetch)}] 📄 {name}")
            print(f"      URL: {url[:65]}...")
            
            # 抓取网页
            result = self.web_fetcher.fetch(url, timeout=45)
            
            if not result.success:
                print(f"      ❌ 抓取失败: {result.error[:50]}")
                self.stats['urls_failed'] += 1
                continue
            
            print(f"      ✅ 成功 (方法: {result.method_used})")
            self.stats['urls_success'] += 1
            
            # 提取职位
            extractor = self.extractors.get(extractor_type, self.extractors['generic'])
            extracted_jobs = extractor.extract(result.content, url)
            
            self.stats['jobs_extracted'] += len(extracted_jobs)
            
            # 转换为 Job 对象并过滤
            for ej in extracted_jobs:
                if ej.match_score >= 3:  # 只保留匹配度较高的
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
                    self.all_jobs.append(job)
                    self.stats['jobs_filtered'] += 1
            
            print(f"      📊 提取 {len(extracted_jobs)} 个职位，保留 {len([j for j in extracted_jobs if j.match_score >= 3])} 个")
            
            # 延迟，避免请求过快
            if i < len(urls_to_fetch):
                delay = SEARCH_CONFIG.get("web_fetch_delay", 2.0)
                time.sleep(delay)
        
        # 去重
        self.all_jobs = self._deduplicate_jobs(self.all_jobs)
        
        self.stats['end_time'] = datetime.now()
        
        # 打印统计
        self._print_stats()
        
        return self.all_jobs
    
    def _deduplicate_jobs(self, jobs: List[Job]) -> List[Job]:
        """根据 URL 去重"""
        seen_urls = set()
        unique_jobs = []
        
        for job in jobs:
            if job.url not in seen_urls:
                seen_urls.add(job.url)
                unique_jobs.append(job)
        
        # 按匹配分数排序
        unique_jobs.sort(key=lambda x: x.match_score, reverse=True)
        
        return unique_jobs
    
    def _print_stats(self):
        """打印搜索统计"""
        duration = (self.stats['end_time'] - self.stats['start_time']).total_seconds()
        
        print("\n" + "="*70)
        print("📊 搜索统计")
        print("="*70)
        print(f"   ⏱️  耗时: {duration:.1f} 秒")
        print(f"   🔗 URL 总数: {self.stats['urls_total']}")
        print(f"   ✅ 成功: {self.stats['urls_success']}")
        print(f"   ❌ 失败: {self.stats['urls_failed']}")
        print(f"   📄 提取职位: {self.stats['jobs_extracted']}")
        print(f"   🎯 保留职位: {len(self.all_jobs)}")
        print("="*70)
    
    def generate_report(self) -> str:
        """生成飞书格式报告"""
        return FeishuFormatter.format_job_report(self.all_jobs, USER_PROFILE)
    
    def save_report(self, filename: str = None) -> str:
        """保存报告到文件"""
        if not filename:
            filename = f"web_report_{datetime.now().strftime('%Y%m%d_%H%M')}.md"
        
        report_dir = Path(__file__).parent / "reports"
        report_dir.mkdir(exist_ok=True)
        
        filepath = report_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(self.generate_report())
        
        print(f"\n💾 报告已保存: {filepath}")
        return str(filepath)
    
    def get_bitable_records(self) -> List[Dict]:
        """
        获取适合写入多维表格的记录格式
        
        返回:
            List[Dict]: 每条记录对应一个职位
        """
        records = []
        
        for job in self.all_jobs:
            # 构建链接字段
            link_field = {
                "text": "查看详情",
                "link": job.url
            }
            
            # 材料映射
            materials_map = {
                "CV": "CV",
                "Motivation Letter": "Motivation Letter", 
                "Transcripts": "Transcripts",
                "Publications": "Publications",
                "Reference Letter": "Reference Letter",
            }
            materials_list = [materials_map.get(m, m) for m in job.materials if m in materials_map]
            
            record = {
                "职位": job.title,
                "机构": job.institution,
                "地点": job.location,
                "薪资": job.salary or "",
                "截止日期": job.deadline or "Open until filled",
                "匹配": job.get_match_stars(),
                "关键词": job.keywords,
                "链接": link_field,
                "要求": job.requirements[:500] if job.requirements else "",
                "材料": materials_list if materials_list else []
            }
            records.append(record)
        
        return records


def main():
    """主函数"""
    # 获取命令行参数
    max_urls = 30
    if len(sys.argv) > 1:
        try:
            max_urls = int(sys.argv[1])
        except ValueError:
            print(f"⚠️  无效的参数: {sys.argv[1]}，使用默认值 30")
    
    # 限制最大值
    max_urls = min(max_urls, len(SEARCH_CONFIG["web_fetch_urls"]))
    
    # 执行搜索
    searcher = WebOnlyJobSearcher()
    jobs = searcher.search(max_urls=max_urls)
    
    # 生成并显示报告
    report = searcher.generate_report()
    print("\n" + report)
    
    # 保存报告
    searcher.save_report()
    
    # 显示多维表格信息
    print("\n" + "="*70)
    print("📝 多维表格信息")
    print("="*70)
    print(f"   URL: {BITABLE_CONFIG['url']}")
    print(f"   App Token: {BITABLE_CONFIG['app_token']}")
    print(f"   Table ID: {BITABLE_CONFIG['table_id']}")
    print(f"   可写入记录数: {len(searcher.get_bitable_records())}")
    print("="*70)
    
    return searcher


if __name__ == "__main__":
    searcher = main()
