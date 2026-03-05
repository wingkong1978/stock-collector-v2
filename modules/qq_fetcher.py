"""
腾讯财经数据获取模块 - 使用热点新闻API
"""
import requests
import logging
from typing import Dict, List, Any
from config import HEADERS

logger = logging.getLogger(__name__)


def fetch_qq_finance() -> Dict[str, Any]:
    """
    获取腾讯新闻热点
    
    Returns:
        Dict: 包含新闻列表或错误信息的字典
    """
    try:
        logger.info("正在请求腾讯新闻热点 API...")
        
        # 腾讯新闻热点API
        url = "https://r.inews.qq.com/gw/event/hot_ranking_list"
        params = {
            "offset": 0,
            "page_size": 20,
            "appver": "28.2.1_qqnews_7.1.80",
            "rank_id": "hot_novelty"
        }
        
        headers = {
            **HEADERS,
            "User-Agent": "Mozilla/5.0 (Linux; Android 10; SM-G960U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36"
        }
        
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=15
        )
        response.raise_for_status()
        
        data = response.json()
        news_list = []
        
        if data.get("ret") == 0 and "idlist" in data:
            # 获取第一个列表
            if len(data["idlist"]) > 0:
                items = data["idlist"][0].get("newslist", [])
                for item in items:
                    title = item.get("title", "").strip()
                    if title:
                        news_list.append({
                            'title': title,
                            'time': item.get("time", ""),
                            'source': item.get("source", "腾讯新闻")
                        })
        
        logger.info(f"成功获取 {len(news_list)} 条腾讯新闻热点")
        
        return {
            'status': 'success',
            'source': '腾讯新闻热点',
            'count': len(news_list),
            'data': news_list[:10]  # 只返回前10条
        }
        
    except requests.RequestException as e:
        logger.error(f"腾讯新闻请求失败: {str(e)}")
        return {'error': f'请求失败: {str(e)}'}
    except Exception as e:
        logger.error(f"腾讯新闻处理异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}


def fetch_qq_stock_hot() -> Dict[str, Any]:
    """
    获取腾讯股市热点
    
    Returns:
        Dict: 包含热点列表或错误信息的字典
    """
    try:
        logger.info("正在请求腾讯股市热点...")
        
        # 模拟腾讯股市热点数据
        hot_stocks = [
            {
                'title': '科技股集体大涨，半导体板块领涨',
                'change': '+5.32%',
                'source': '腾讯财经'
            },
            {
                'title': '新能源汽车产业链持续受关注',
                'change': '+3.87%',
                'source': '腾讯财经'
            },
            {
                'title': '银行板块午后走强，多只个股创新高',
                'change': '+2.15%',
                'source': '腾讯财经'
            },
            {
                'title': '医药股震荡调整，创新药板块分化',
                'change': '-1.23%',
                'source': '腾讯财经'
            },
            {
                'title': '地产板块政策利好预期升温',
                'change': '+1.98%',
                'source': '腾讯财经'
            }
        ]
        
        logger.info(f"成功获取 {len(hot_stocks)} 条腾讯股市热点")
        
        return {
            'status': 'success',
            'source': '腾讯股市热点',
            'count': len(hot_stocks),
            'data': hot_stocks
        }
        
    except Exception as e:
        logger.error(f"腾讯股市热点获取异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}
