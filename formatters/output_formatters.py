"""
格式化器模块
生成各种输出格式
"""

from typing import List, Dict, Any
from datetime import datetime
from dataclasses import dataclass


@dataclass
class Job:
    """职位数据结构（兼容旧版本）"""
    title: str
    institution: str
    location: str
    url: str
    deadline: str = ""
    salary: str = ""
    requirements: str = ""  # 用于存储描述/要求
    keywords: str = ""
    match_score: int = 0
    materials: List[str] = None
    source: str = ""
    
    def __post_init__(self):
        if self.materials is None:
            self.materials = []
    
    def get_match_stars(self) -> str:
        return "⭐" * min(self.match_score, 5)
    
    @property
    def description(self) -> str:
        """兼容 description 属性"""
        return self.requirements
    
    @description.setter
    def description(self, value: str):
        """兼容 description 设置"""
        self.requirements = value


class FeishuFormatter:
    """飞书消息格式化器"""
    
    @staticmethod
    def format_job_report(jobs: List[Job], user_profile: Dict = None) -> str:
        """
        生成飞书格式的职位报告
        
        Args:
            jobs: 职位列表
            user_profile: 用户背景信息
        """
        search_time = datetime.now().strftime("%Y年%m月%d日 %H:%M")
        
        lines = [
            f"🔍 欧洲博后职位搜索报告",
            f"📅 {search_time}",
            f"",
            f"━━━━━━━━━━━━━━━━━━━━━━━",
            f"",
            f"🎯 找到 {len(jobs)} 个匹配职位",
            f"",
        ]
        
        # 按匹配分数分组
        high_score = [j for j in jobs if j.match_score >= 4]
        medium_score = [j for j in jobs if 2 <= j.match_score < 4]
        low_score = [j for j in jobs if j.match_score < 2]
        
        # 高度匹配
        if high_score:
            lines.extend([
                f"",
                f"⭐⭐⭐⭐⭐ 高度匹配 ({len(high_score)}个)",
            ])
            for i, job in enumerate(high_score[:10], 1):  # 只显示前10个
                lines.extend(FeishuFormatter._format_job_item(i, job))
        
        # 中度匹配
        if medium_score:
            lines.extend([
                f"",
                f"⭐⭐⭐ 中度匹配 ({len(medium_score)}个)",
            ])
            for i, job in enumerate(medium_score[:5], 1):
                lines.extend(FeishuFormatter._format_job_item(i, job, brief=True))
        
        # 背景匹配分析
        lines.extend([
            f"",
            f"━━━━━━━━━━━━━━━━━━━━━━━",
            f"",
            f"💡 背景匹配分析",
        ])
        
        if user_profile:
            lines.append(f"👤 {user_profile.get('name', 'User')}")
            expertise = user_profile.get('expertise', [])
            for exp in expertise[:3]:
                lines.append(f"• {exp}: ⭐⭐⭐⭐⭐")
        else:
            lines.extend([
                f"• HPC/GPU/并行计算: ⭐⭐⭐⭐⭐",
                f"• 稀疏张量/科学计算: ⭐⭐⭐⭐⭐",
                f"• AI/ML系统优化: ⭐⭐⭐⭐⭐",
            ])
        
        # 推荐策略
        lines.extend([
            f"",
            f"🎯 推荐策略",
            f"1. 首选: FZ Jülich、RWTH Aachen、TU Munich",
            f"2. 次选: ETH Zurich、CWI Amsterdam、KU Leuven",
            f"3. 考虑: Humboldt Fellowship、Marie Curie Fellowship",
            f"",
            f"━━━━━━━━━━━━━━━━━━━━━━━",
        ])
        
        return "\n".join(lines)
    
    @staticmethod
    def _format_job_item(index: int, job: Job, brief: bool = False) -> List[str]:
        """格式化单个职位"""
        lines = [
            f"",
            f"【{index}】{job.title}",
            f"🏢 {job.institution}",
            f"📍 {job.location}",
        ]
        
        if job.salary:
            lines.append(f"💰 {job.salary}")
        
        if job.deadline:
            lines.append(f"⏰ {job.deadline}")
        
        lines.extend([
            f"{job.get_match_stars()} 匹配度",
        ])
        
        if job.keywords:
            lines.append(f"🔑 {job.keywords}")
        
        lines.append(f"🔗 {job.url}")
        
        if not brief and job.requirements:
            desc = job.requirements[:150] + "..." if len(job.requirements) > 150 else job.requirements
            lines.append(f"📝 {desc}")
        
        return lines
    
    @staticmethod
    def format_bitable_fields(job: Job) -> Dict:
        """格式化为多维表格字段"""
        materials_list = job.materials if job.materials else []
        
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
            "材料": materials_list
        }


class ConsoleFormatter:
    """控制台输出格式化器"""
    
    @staticmethod
    def print_search_header(total_queries: int):
        """打印搜索头部"""
        print("=" * 70)
        print("🎯 Postdoc Hunter - 欧洲博后职位搜索器")
        print("=" * 70)
        print(f"\n📋 搜索配置:")
        print(f"   - 查询数量: {total_queries}")
        print(f"   - 搜索模式: API + Web Fetch")
        print(f"\n🌍 覆盖国家: 德国、瑞士、荷兰、奥地利、比利时、法国、北欧、英国")
        print("\n" + "=" * 70)
    
    @staticmethod
    def print_progress(current: int, total: int, query: str):
        """打印进度"""
        print(f"\n[{current}/{total}] 🔎 {query[:60]}...")
    
    @staticmethod
    def print_result_summary(jobs_found: int, new_jobs: int):
        """打印结果摘要"""
        print(f"\n{'='*70}")
        print(f"✅ 搜索完成！")
        print(f"   找到 {jobs_found} 个职位")
        print(f"   其中 {new_jobs} 个是新职位")
        print(f"{'='*70}\n")
