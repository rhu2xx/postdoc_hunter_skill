#!/usr/bin/env python3
"""
博查 AI 搜索测试脚本
文档: https://open.bochaai.com/
"""

import requests
import json
import os
from typing import List, Dict, Optional

# 配置
BOCHA_API_KEY = os.getenv("BOCHA_API_KEY", "")  # 从环境变量读取
BOCHA_API_URL = "https://api.bochaai.com/v1/web-search"


def bocha_search(query: str, count: int = 10) -> Optional[Dict]:
    """
    使用博查 AI 搜索
    
    Args:
        query: 搜索查询
        count: 返回结果数量 (1-50)
    
    Returns:
        搜索结果字典
    """
    if not BOCHA_API_KEY:
        print("❌ 错误: 请设置 BOCHA_API_KEY 环境变量")
        return None
    
    headers = {
        "Authorization": f"Bearer {BOCHA_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "query": query,
        "count": count,
        "freshness": "noLimit",  # 时间范围: noLimit, day, week, month
        "summary": True,  # 返回摘要
    }
    
    try:
        response = requests.post(
            BOCHA_API_URL,
            headers=headers,
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.HTTPError as e:
        if response.status_code == 401:
            print("❌ API Key 无效，请检查 BOCHA_API_KEY")
        elif response.status_code == 429:
            print("❌ 请求过于频繁，请稍后再试")
        else:
            print(f"❌ HTTP 错误: {e}")
        return None
    
    except Exception as e:
        print(f"❌ 请求错误: {e}")
        return None


def parse_bocha_results(data: Dict) -> List[Dict]:
    """解析博查搜索结果"""
    results = []
    
    if not data or "webPages" not in data:
        return results
    
    web_pages = data["webPages"].get("value", [])
    
    for page in web_pages:
        result = {
            "title": page.get("name", ""),
            "url": page.get("url", ""),
            "snippet": page.get("snippet", ""),
            "summary": page.get("summary", ""),
            "site_name": page.get("siteName", ""),
            "date": page.get("datePublished", ""),
        }
        results.append(result)
    
    return results


def test_bocha_search():
    """测试博查 AI 搜索"""
    print("=" * 60)
    print("博查 AI 搜索测试")
    print("=" * 60)
    
    # 测试查询
    test_queries = [
        "Germany postdoc HPC GPU 2026",
        "RWTH Aachen postdoc position",
    ]
    
    for query in test_queries:
        print(f"\n🔍 搜索: {query}")
        print("-" * 60)
        
        data = bocha_search(query, count=5)
        
        if data:
            results = parse_bocha_results(data)
            print(f"✅ 找到 {len(results)} 个结果\n")
            
            for i, result in enumerate(results[:3], 1):
                print(f"{i}. {result['title']}")
                print(f"   🌐 {result['site_name']}")
                print(f"   📅 {result['date'][:10] if result['date'] else 'N/A'}")
                print(f"   📝 {result['summary'][:150]}...")
                print(f"   🔗 {result['url'][:60]}...")
                print()
        else:
            print("❌ 搜索失败")
    
    print("=" * 60)


if __name__ == "__main__":
    test_bocha_search()
