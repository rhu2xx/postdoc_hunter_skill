#!/usr/bin/env python3
"""
Web Fetch Markdown 封装器
调用 web-fetch-markdown skill 进行网页抓取
"""

import json
import subprocess
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class FetchResult:
    """抓取结果"""
    success: bool
    content: str
    method_used: Optional[str]
    error: Optional[str]


class WebFetchMarkdownClient:
    """Web Fetch Markdown 客户端"""
    
    def __init__(self, method: str = 'auto'):
        self.method = method
        self.skill_path = Path('/root/.openclaw/skills/web-fetch-markdown/scripts/fetch_markdown.py')
    
    def fetch(self, url: str, timeout: int = 60) -> FetchResult:
        """
        抓取网页并返回 markdown 内容
        
        Args:
            url: 要抓取的 URL
            timeout: 超时时间（秒）
        
        Returns:
            FetchResult: 抓取结果
        """
        if not self.skill_path.exists():
            return FetchResult(
                success=False,
                content='',
                method_used=None,
                error='web-fetch-markdown skill not found'
            )
        
        try:
            cmd = [
                'python3', str(self.skill_path),
                url,
                '--method', self.method,
                '--json'
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout
            )
            
            if result.returncode == 0:
                data = json.loads(result.stdout)
                return FetchResult(
                    success=data.get('success', False),
                    content=data.get('content', ''),
                    method_used=data.get('method_used'),
                    error=None
                )
            else:
                return FetchResult(
                    success=False,
                    content='',
                    method_used=None,
                    error=result.stderr or 'Unknown error'
                )
                
        except subprocess.TimeoutExpired:
            return FetchResult(
                success=False,
                content='',
                method_used=None,
                error=f'Timeout after {timeout}s'
            )
        except Exception as e:
            return FetchResult(
                success=False,
                content='',
                method_used=None,
                error=str(e)
            )
    
    def fetch_multiple(self, urls: list, delay: float = 2.0) -> Dict[str, FetchResult]:
        """
        批量抓取多个 URL
        
        Args:
            urls: URL 列表
            delay: 每次抓取间隔（秒）
        
        Returns:
            Dict[str, FetchResult]: URL -> 结果的映射
        """
        import time
        
        results = {}
        for url in urls:
            print(f"  Fetching: {url[:60]}...")
            result = self.fetch(url)
            results[url] = result
            
            if result.success:
                print(f"    ✅ {result.method_used}")
            else:
                print(f"    ❌ {result.error[:50]}")
            
            if delay > 0:
                time.sleep(delay)
        
        return results
