#!/usr/bin/env python3
"""
Postdoc Hunter - 主搜索脚本（增强版）
结合 kimi_search API，支持 rate limit 处理和分批执行
"""

import json
import os
import sys
import time
import re
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, asdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import SEARCH_CONFIG, USER_PROFILE, KEYWORDS, BITABLE_CONFIG
from formatter import Job, FeishuFormatter


class RateLimitHandler:
    """Rate limit 处理器"""
    
    def __init__(self, delay_seconds: float = 2.0, max_retries: int = 3):
        self.delay_seconds = delay_seconds
        self.max_retries = max_retries
        self.last_request_time = 0
    
    def wait_if_needed(self):
        """在请求之间添加延迟"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        if time_since_last < self.delay_seconds:
            sleep_time = self.delay_seconds - time_since_last
            print(f"⏱️  Rate limit: 等待 {sleep_time:.1f} 秒...")
            time.sleep(sleep_time)
        self.last_request_time = time.time()
    
    def execute_with_retry(self, func, *args, **kwargs):
        """执行函数，遇到错误时重试"""
        for attempt in range(self.max_retries):
            try:
                self.wait_if_needed()
                result = func(*args, **kwargs)
                return result
            except Exception as e:
                error_msg = str(e).lower()
                if "rate limit" in error_msg or "too many requests" in error_msg:
                    wait_time = (attempt + 1) * 5  # 递增等待时间
                    print(f"⚠️  Rate limit 触发，等待 {wait_time} 秒后重试...")
                    time.sleep(wait_time)
                elif attempt < self.max_retries - 1:
                    print(f"⚠️  错误: {e}，重试 {attempt + 1}/{self.max_retries}...")
                    time.sleep(2)
                else:
                    print(f"❌  最终错误: {e}")
                    raise
        return None


class BitableManager:
    """多维表格管理器"""
    
    def __init__(self, app_token: str, table_id: str):
        self.app_token = app_token
        self.table_id = table_id
        self.existing_urls = set()
    
    def load_existing_records(self) -> List[str]:
        """加载已存在的职位 URL（用于去重）"""
        # 这里在实际执行时会通过 feishu_bitable_list_records 获取
        # 现在返回空列表，实际使用时需要外部调用
        return list(self.existing_urls)
    
    def is_duplicate(self, url: str) -> bool:
        """检查是否重复"""
        return url in self.existing_urls
    
    def add_record(self, job: Job):
        """添加记录到集合（用于跟踪）"""
        self.existing_urls.add(job.url)
    
    def format_bitable_fields(self, job: Job) -> Dict:
        """格式化职位数据为多维表格字段"""
        materials_map = {
            "CV": "CV",
            "Motivation Letter": "Motivation Letter", 
            "Transcripts": "Transcripts",
            "Publications": "Publications",
            "Reference Letter": "Reference Letter",
        }
        
        materials_list = []
        for m in job.materials:
            if m in materials_map:
                materials_list.append(materials_map[m])
        
        # 构建链接字段
        link_field = {
            "text": "查看详情",
            "link": job.url
        }
        
        return {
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


class JobSearcher:
    """职位搜索器"""
    
    def __init__(self):
        self.rate_handler = RateLimitHandler(delay_seconds=2.0, max_retries=3)
        self.bitable = BitableManager(
            app_token=BITABLE_CONFIG["app_token"],
            table_id=BITABLE_CONFIG["table_id"]
        )
        self.all_jobs = []
        self.new_jobs = []
    
    def calculate_match_score(self, text: str) -> Tuple[int, List[str]]:
        """计算职位匹配度分数和关键词"""
        text_lower = text.lower()
        score = 0
        matched_keywords = []
        
        # 核心关键词 +3
        for kw in KEYWORDS["core"]:
            if kw in text_lower:
                score += 3
                matched_keywords.append(kw)
        
        # 相关关键词 +2
        for kw in KEYWORDS["related"]:
            if kw in text_lower:
                score += 2
                if kw not in matched_keywords:
                    matched_keywords.append(kw)
        
        # 基础关键词 +1
        for kw in KEYWORDS["basic"]:
            if kw in text_lower:
                score += 1
        
        return score, matched_keywords
    
    def parse_search_result(self, result: Dict, query: str = "") -> Optional[Job]:
        """解析 kimi_search 结果为 Job 对象"""
        try:
            title = result.get("title", "Unknown Position")
            url = result.get("url", "")
            content = result.get("content", "") or result.get("summary", "")
            
            if not url or self.bitable.is_duplicate(url):
                return None
            
            # 提取机构名称（扩展列表）
            institution = "Unknown"
            inst_keywords = [
                ("KIT", "KIT"),
                ("RWTH Aachen", "RWTH Aachen"),
                ("FZ Jülich", "FZ Jülich"),
                ("MPI", "MPI"),
                ("TUM", "TU Munich"),
                ("TU Munich", "TU Munich"),
                ("ETH Zurich", "ETH Zurich"),
                ("EPFL", "EPFL"),
                ("CWI", "CWI Amsterdam"),
                ("TU Delft", "TU Delft"),
                ("University of Cologne", "University of Cologne"),
                ("KU Leuven", "KU Leuven"),
                ("INRIA", "INRIA"),
                ("DTU", "DTU Denmark"),
                ("KTH", "KTH Sweden"),
                ("Cambridge", "Cambridge"),
                ("Imperial", "Imperial College"),
            ]
            
            full_text = (title + " " + content).lower()
            for keyword, inst_name in inst_keywords:
                if keyword.lower() in full_text:
                    institution = inst_name
                    break
            
            # 提取地点
            location = self._extract_location(full_text)
            
            # 提取截止日期
            deadline = self._extract_deadline(content)
            
            # 计算匹配度
            match_score, keywords_list = self.calculate_match_score(full_text)
            
            # 转换为1-5星
            star_rating = min(match_score // 3, 5)
            if star_rating < 1:
                star_rating = 1
            
            # 提取薪资信息
            salary = self._extract_salary(content)
            
            return Job(
                title=title,
                institution=institution,
                location=location,
                url=url,
                deadline=deadline,
                salary=salary,
                requirements=content[:400],
                keywords=", ".join(keywords_list[:8]),
                match_score=star_rating,
                materials=["CV", "Motivation Letter", "Publications"],
                source=query
            )
        except Exception as e:
            print(f"❌ 解析结果错误: {e}")
            return None
    
    def _extract_location(self, text_lower: str) -> str:
        """提取地点"""
        locations = [
            ("karlsruhe", "Karlsruhe, Germany"),
            ("aachen", "Aachen, Germany"),
            ("jülich|juelich", "Jülich, Germany"),
            ("saarbrücken|saarbrucken", "Saarbrücken, Germany"),
            ("munich|münchen", "Munich, Germany"),
            ("zurich|zürich", "Zurich, Switzerland"),
            ("lausanne", "Lausanne, Switzerland"),
            ("amsterdam", "Amsterdam, Netherlands"),
            ("delft", "Delft, Netherlands"),
            ("vienna|wien", "Vienna, Austria"),
            ("leuven", "Leuven, Belgium"),
            ("paris", "Paris, France"),
            ("copenhagen", "Copenhagen, Denmark"),
            ("stockholm", "Stockholm, Sweden"),
            ("oslo", "Oslo, Norway"),
            ("cambridge", "Cambridge, UK"),
            ("london", "London, UK"),
        ]
        
        for pattern, location in locations:
            if re.search(pattern, text_lower):
                return location
        
        return "Europe"
    
    def _extract_deadline(self, content: str) -> str:
        """提取截止日期"""
        date_patterns = [
            r"(?:deadline|until|by)[:\s]+(\w+ \d{1,2},? \d{4})",
            r"(\d{1,2} [A-Za-z]+ \d{4})",
            r"(?:apply|application)[:\s]+(\w+ \d{1,2})",
            r"closing(?:\s+on)?[:\s]+(\d{4}-\d{2}-\d{2})",
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return "Open until filled"
    
    def _extract_salary(self, content: str) -> str:
        """提取薪资信息"""
        content_lower = content.lower()
        
        if "tv-l" in content_lower:
            return "TV-L E13"
        elif "tvöd" in content_lower:
            return "TVöD"
        elif "eur" in content_lower:
            # 尝试提取具体金额
            eur_match = re.search(r'(\d{2,3},?\d{3})\s*eur', content_lower)
            if eur_match:
                return f"€{eur_match.group(1)}"
        elif "chf" in content_lower:
            chf_match = re.search(r'(\d{2,3},?\d{3})\s*chf', content_lower)
            if chf_match:
                return f"CHF {chf_match.group(1)}"
        
        return ""
    
    def search_batch(self, queries: List[str], batch_size: int = 5) -> List[Job]:
        """分批搜索职位"""
        all_jobs = []
        total_queries = len(queries)
        
        print(f"\n🔍 开始搜索，共 {total_queries} 个查询，每批 {batch_size} 个\n")
        
        for i in range(0, total_queries, batch_size):
            batch = queries[i:i+batch_size]
            batch_num = i // batch_size + 1
            total_batches = (total_queries + batch_size - 1) // batch_size
            
            print(f"\n📦 批次 {batch_num}/{total_batches}")
            print("=" * 60)
            
            for query in batch:
                print(f"\n🔎 搜索: {query[:60]}...")
                # 这里返回查询配置，实际搜索由外部 agent 执行
                # 外部 agent 应该使用 rate_handler.execute_with_retry
            
            if i + batch_size < total_queries:
                print(f"\n⏱️  批次间等待 3 秒...")
                time.sleep(3)
        
        return all_jobs
    
    def filter_high_match_jobs(self, jobs: List[Job], min_score: int = 4) -> List[Job]:
        """过滤高匹配职位"""
        return [job for job in jobs if job.match_score >= min_score]
    
    def generate_report(self, jobs: List[Job]) -> str:
        """生成搜索报告"""
        return FeishuFormatter.format_job_report(jobs)
    
    def get_bitable_fields_list(self, jobs: List[Job]) -> List[Dict]:
        """获取多维表格字段列表"""
        return [self.bitable.format_bitable_fields(job) for job in jobs]


def main():
    """主函数"""
    searcher = JobSearcher()
    
    print("=" * 70)
    print("🎯 Postdoc Hunter - 欧洲博后职位搜索器")
    print("=" * 70)
    print(f"\n📋 搜索配置:")
    print(f"   - 查询数量: {len(SEARCH_CONFIG['kimi_queries'])}")
    print(f"   - 最低匹配分数: {SEARCH_CONFIG['min_match_score']}")
    print(f"   - 每批查询数: 5")
    print(f"   - Rate limit 延迟: 2秒")
    print(f"\n🌍 覆盖国家: 德国、瑞士、荷兰、奥地利、比利时、法国、北欧、英国")
    print(f"\n📊 多维表格: {BITABLE_CONFIG['url']}")
    print("\n" + "=" * 70)
    
    # 返回搜索配置供外部使用
    return {
        "queries": SEARCH_CONFIG["kimi_queries"],
        "bitable_config": BITABLE_CONFIG,
        "searcher": searcher
    }


if __name__ == "__main__":
    result = main()
    print(f"\n✅ 配置加载完成，共 {len(result['queries'])} 个搜索查询")
