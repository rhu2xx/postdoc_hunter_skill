"""
职位提取器模块
从网页内容中提取职位信息
"""

import re
from typing import List, Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class JobExtracted:
    """提取的职位信息"""
    title: str
    institution: str
    location: str
    url: str
    deadline: str = ""
    description: str = ""  # 职位描述
    keywords: str = ""
    match_score: int = 0


class BaseExtractor:
    """基础提取器"""
    
    def __init__(self, keywords_config: Dict[str, set]):
        self.keywords = keywords_config
    
    def calculate_match_score(self, text: str) -> tuple[int, List[str]]:
        """计算匹配分数"""
        text_lower = text.lower()
        score = 0
        matched = []
        
        # 核心关键词 +3
        for kw in self.keywords.get("core", []):
            if kw.lower() in text_lower:
                score += 3
                matched.append(kw)
        
        # 相关关键词 +2
        for kw in self.keywords.get("related", []):
            if kw.lower() in text_lower:
                score += 2
                if kw not in matched:
                    matched.append(kw)
        
        # 基础关键词 +1
        for kw in self.keywords.get("basic", []):
            if kw.lower() in text_lower:
                score += 1
        
        return score, matched
    
    def extract_deadline(self, text: str) -> str:
        """提取截止日期"""
        patterns = [
            r'(?:deadline|until|by)[:\s]+(\w+ \d{1,2},? \d{4})',
            r'(\d{1,2} [A-Za-z]+ \d{4})',
            r'(?:apply|application)[:\s]+(\w+ \d{1,2})',
            r'closing(?:\s+on)?[:\s]+(\d{4}-\d{2}-\d{2})',
            r'(\d{4}-\d{2}-\d{2})',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return "Open until filled"
    
    def extract_location(self, text: str) -> str:
        """提取地点"""
        locations = [
            (r'karlsruhe', 'Karlsruhe, Germany'),
            (r'aachen', 'Aachen, Germany'),
            (r'jülich|juelich', 'Jülich, Germany'),
            (r'saarbrücken|saarbrucken', 'Saarbrücken, Germany'),
            (r'munich|münchen', 'Munich, Germany'),
            (r'berlin', 'Berlin, Germany'),
            (r'zurich|zürich', 'Zurich, Switzerland'),
            (r'lausanne', 'Lausanne, Switzerland'),
            (r'amsterdam', 'Amsterdam, Netherlands'),
            (r'delft', 'Delft, Netherlands'),
            (r'vienna|wien', 'Vienna, Austria'),
            (r'leuven', 'Leuven, Belgium'),
            (r'paris', 'Paris, France'),
            (r'copenhagen', 'Copenhagen, Denmark'),
            (r'stockholm', 'Stockholm, Sweden'),
            (r'oslo', 'Oslo, Norway'),
            (r'cambridge', 'Cambridge, UK'),
            (r'london', 'London, UK'),
        ]
        
        text_lower = text.lower()
        for pattern, location in locations:
            if re.search(pattern, text_lower):
                return location
        
        return "Europe"


class GenericExtractor(BaseExtractor):
    """通用职位提取器"""
    
    def extract(self, markdown: str, source_url: str) -> List[JobExtracted]:
        """从 markdown 中提取职位列表"""
        jobs = []
        lines = markdown.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 检测职位标题
            if self._is_job_title(line):
                job = self._parse_job_line(line, source_url)
                if job:
                    score, keywords = self.calculate_match_score(
                        f"{job.title} {job.description}"
                    )
                    job.match_score = score
                    job.keywords = ", ".join(keywords[:5])
                    jobs.append(job)
        
        return jobs
    
    def _is_job_title(self, line: str) -> bool:
        """判断是否为职位标题"""
        job_keywords = [
            'postdoc', 'postdoctoral', 'phd', 'researcher',
            'research fellow', 'research associate', 'scientist'
        ]
        
        line_lower = line.lower()
        return any(kw in line_lower for kw in job_keywords) and len(line) < 200
    
    def _parse_job_line(self, line: str, source_url: str) -> Optional[JobExtracted]:
        """解析职位行"""
        # 尝试提取链接
        url_match = re.search(r'\[([^\]]+)\]\(([^)]+)\)', line)
        if url_match:
            title = url_match.group(1)
            url = url_match.group(2)
            if not url.startswith('http'):
                url = source_url
        else:
            title = line.strip('#*[] ')
            url = source_url
        
        # 清理标题
        title = title.strip()
        if len(title) > 150:
            title = title[:150] + "..."
        
        return JobExtracted(
            title=title,
            institution=self._extract_institution(source_url),
            location=self.extract_location(line),
            url=url,
            deadline="See listing"
        )
    
    def _extract_institution(self, url: str) -> str:
        """从 URL 提取机构"""
        domain_map = {
            'fz-juelich': 'FZ Jülich',
            'rwth-aachen': 'RWTH Aachen',
            'tum': 'TU Munich',
            'tu-berlin': 'TU Berlin',
            'mpi-inf': 'MPI for Informatics',
            'mpi-sws': 'MPI for Software Systems',
            'ethz': 'ETH Zurich',
            'epfl': 'EPFL',
            'cwi': 'CWI Amsterdam',
            'tudelft': 'TU Delft',
            'kuleuven': 'KU Leuven',
            'inria': 'INRIA',
            'cambridge': 'Cambridge',
            'imperial': 'Imperial College',
            'euraxess': 'EURAXESS',
        }
        
        url_lower = url.lower()
        for key, name in domain_map.items():
            if key in url_lower:
                return name
        
        return 'Research Institution'


class EURAXESSExtractor(GenericExtractor):
    """EURAXESS 专用提取器"""
    
    def extract(self, markdown: str, source_url: str) -> List[JobExtracted]:
        """提取 EURAXESS 职位"""
        jobs = []
        
        # EURAXESS 通常有明确的职位区块
        # 查找包含 "Postdoctoral" 或 "Researcher" 的段落
        sections = markdown.split('\n\n')
        
        for section in sections:
            if not section.strip():
                continue
            
            # 检查是否包含职位关键词
            if any(kw in section.lower() for kw in ['postdoc', 'researcher', 'phd']):
                # 提取第一行作为标题
                lines = section.split('\n')
                title_line = lines[0].strip()
                
                # 清理标题
                title = title_line.strip('#*[] ')
                
                # 提取链接
                url = source_url
                url_match = re.search(r'\((https?://[^)]+)\)', section)
                if url_match:
                    url = url_match.group(1)
                
                # 提取截止日期
                deadline = self.extract_deadline(section)
                
                job = JobExtracted(
                    title=title[:150],
                    institution='EURAXESS',
                    location=self.extract_location(section),
                    url=url,
                    deadline=deadline,
                    description=section[:500]
                )
                
                score, keywords = self.calculate_match_score(section)
                job.match_score = score
                job.keywords = ", ".join(keywords[:5])
                
                jobs.append(job)
        
        return jobs
