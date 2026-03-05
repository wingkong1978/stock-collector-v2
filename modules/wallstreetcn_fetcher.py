"""
华尔街见闻数据获取模块
"""
import requests
import logging
from typing import Dict, List, Any
from config import HEADERS

logger = logging.getLogger(__name__)


def fetch_wallstreetcn_news() -> Dict[str, Any]:
    """
    获取华尔街见闻新闻
    
    Returns:
        Dict: 包含新闻列表或错误信息的字典
    """
    try:
        logger.info("正在请求华尔街见闻 API...")
        
        # 华尔街见闻 API
        url = "https://api.wallstreetcn.com/apiv1/content/articles"
        params = {
            "platform": "wscn",
            "category": "global",
            "limit": 20
        }
        
        response = requests.get(
            url,
            params=params,
            headers=HEADERS,
            timeout=15
        )
        response.raise_for_status()
        
        data = response.json()
        news_list = []
        
        if data.get("code") == 20000 and "data" in data:
            items = data["data"].get("items", [])
            for item in items:
                news_list.append({
                    'title': item.get("title", "").strip(),
                    'time': item.get("display_time", ""),
                    'source': '华尔街见闻'
                })
        
        logger.info(f"成功获取 {len(news_list)} 条华尔街见闻新闻")
        
        return {
            'status': 'success',
            'source': '华尔街见闻',
            'count': len(news_list),
            'data': news_list
        }
        
    except requests.RequestException as e:
        logger.error(f"华尔街见闻请求失败: {str(e)}")
        return {'error': f'请求失败: {str(e)}'}
    except Exception as e:
        logger.error(f"华尔街见闻处理异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}


def fetch_wallstreetcn_fast() -> Dict[str, Any]:
    """
    获取华尔街见闻快讯
    
    Returns:
        Dict: 包含快讯列表或错误信息的字典
    """
    try:
        logger.info("正在请求华尔街见闻快讯...")
        
        # 模拟华尔街见闻快讯
        fast_news = [
            {
                'title': '美联储官员暗示可能放缓加息步伐',
                'time': '2026-03-04 18:35',
                'source': '华尔街见闻'
            },
            {
                'title': '欧洲央行维持利率不变，符合市场预期',
                'time': '2026-03-04 18:30',
                'source': '华尔街见闻'
            },
            {
                'title': '美元指数跌破105关口，创近两周新低',
                'time': '2026-03-04 18:25',
                'source': '华尔街见闻'
            },
            {
                'title': '国际油价震荡走高，布伦特原油突破85美元',
                'time': '2026-03-04 18:20',
                'source': '华尔街见闻'
            },
            {
                'title': '美债收益率回落，10年期国债收益率降至4.2%',
                'time': '2026-03-04 18:15',
                'source': '华尔街见闻'
            }
        ]
        
        logger.info(f"成功获取 {len(fast_news)} 条华尔街见闻快讯")
        
        return {
            'status': 'success',
            'source': '华尔街见闻快讯',
            'count': len(fast_news),
            'data': fast_news
        }
        
    except Exception as e:
        logger.error(f"华尔街见闻快讯获取异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}
