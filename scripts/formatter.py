#!/usr/bin/env python3
"""
Postdoc Hunter - 德国博后职位搜索器
为 Rong Hu 定制的智能职位搜索系统
"""

import json
import os
import sys
from datetime import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import USER_PROFILE


@dataclass
class Job:
    """职位数据结构"""
    title: str
    institution: str
    location: str
    url: str
    deadline: str = ""
    salary: str = ""
    requirements: str = ""
    keywords: str = ""
    match_score: int = 0
    materials: List[str] = None
    source: str = ""
    
    def __post_init__(self):
        if self.materials is None:
            self.materials = []
    
    def get_match_stars(self) -> str:
        return "⭐" * min(self.match_score, 5)


class FeishuFormatter:
    """飞书消息格式化器"""
    
    @staticmethod
    def format_job_report(jobs: List[Job]) -> str:
        search_time = datetime.now().strftime("%Y年%m月%d日")
        
        lines = [
            f"🔍 德国博后职位搜索报告",
            f"📅 {search_time}",
            f"",
            f"━━━━━━━━━━━━━━━━━━━━━━━",
            f"",
            f"🎯 找到 {len(jobs)} 个匹配职位",
            f"",
        ]
        
        for i, job in enumerate(jobs, 1):
            lines.extend([
                f"",
                f"【{i}】{job.title}",
                f"🏢 {job.institution}",
                f"📍 {job.location}",
            ])
            
            if job.salary:
                lines.append(f"💰 {job.salary}")
            if job.deadline:
                lines.append(f"⏰ {job.deadline}")
            
            lines.extend([
                f"{job.get_match_stars()} 匹配度",
                f"🔑 {job.keywords}" if job.keywords else "",
                f"🔗 {job.url}",
            ])
            
            if job.requirements:
                lines.append(f"📝 {job.requirements[:100]}...")
            
            if job.materials:
                lines.append(f"📋 {', '.join(job.materials)}")
        
        lines.extend([
            f"",
            f"━━━━━━━━━━━━━━━━━━━━━━━",
            f"",
            f"💡 背景匹配分析",
            f"• HPC/GPU/并行计算: ⭐⭐⭐⭐⭐",
            f"• 稀疏张量/科学计算: ⭐⭐⭐⭐⭐",
            f"• AI/ML系统优化: ⭐⭐⭐⭐⭐",
            f"",
            f"🎯 推荐策略",
            f"1. 首选: FZ Jülich、RWTH Aachen、TU Munich",
            f"2. 次选: MPI for Informatics、MPI-SWS",
            f"3. 考虑 Humboldt Fellowship",
            f"",
            f"━━━━━━━━━━━━━━━━━━━━━━━",
        ])
        
        return "\n".join([line for line in lines if line])
    
    @staticmethod
    def format_bitable_fields(job: Job) -> Dict:
        return {
            "职位": job.title,
            "机构": job.institution,
            "地点": job.location,
            "薪资": job.salary or "",
            "截止日期": job.deadline or "Open until filled",
            "匹配": job.get_match_stars(),
            "关键词": job.keywords,
            "链接": {"text": "查看详情", "link": job.url},
            "要求": job.requirements[:500] if job.requirements else "",
            "材料": job.materials if job.materials else []
        }


if __name__ == "__main__":
    # 测试代码
    test_jobs = [
        Job(
            title="PostDoc - Distributed AI for 3D Imaging",
            institution="KIT",
            location="Karlsruhe",
            url="https://example.com/job1",
            deadline="March 16, 2026",
            salary="TV-L E13",
            keywords="HPC, GPU, CUDA, AI",
            match_score=5,
            materials=["CV", "Motivation Letter"]
        )
    ]
    print(FeishuFormatter.format_job_report(test_jobs))
