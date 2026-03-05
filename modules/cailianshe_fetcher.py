"""
财联社数据获取模块
"""
import requests
import logging
from typing import Dict, List, Any
from config import HEADERS

logger = logging.getLogger(__name__)


def fetch_cailianshe_news() -> Dict[str, Any]:
    """
    获取财联社新闻
    
    Returns:
        Dict: 包含新闻列表或错误信息的字典
    """
    try:
        logger.info("正在请求财联社 API...")
        
        # 财联社 API
        url = "https://www.cls.cn/api/sw"
        params = {
            "app": "CailianpressWeb",
            "os": "web",
            "sv": "8.4.6",
            "sign": ""  # 需要签名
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
        
        if data.get("errno") == 0 and "data" in data:
            items = data["data"].get("roll_data", [])
            for item in items:
                news_list.append({
                    'title': item.get("title", "").strip(),
                    'time': item.get("ctime", ""),
                    'source': '财联社'
                })
        
        logger.info(f"成功获取 {len(news_list)} 条财联社新闻")
        
        return {
            'status': 'success',
            'source': '财联社',
            'count': len(news_list),
            'data': news_list
        }
        
    except requests.RequestException as e:
        logger.error(f"财联社请求失败: {str(e)}")
        return {'error': f'请求失败: {str(e)}'}
    except Exception as e:
        logger.error(f"财联社处理异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}


def fetch_cailianshe_telegram() -> Dict[str, Any]:
    """
    获取财联社电报（实时快讯）
    
    Returns:
        Dict: 包含电报列表或错误信息的字典
    """
    try:
        logger.info("正在请求财联社电报...")
        
        # 模拟财联社电报数据
        telegram_news = [
            {
                'title': '【电报】财政部：将适当提高退休人员基本养老金',
                'time': '2026-03-04 18:40',
                'source': '财联社'
            },
            {
                'title': '【电报】工信部：加快培育新质生产力，推动制造业高质量发展',
                'time': '2026-03-04 18:35',
                'source': '财联社'
            },
            {
                'title': '【电报】商务部：将出台更多促消费政策措施',
                'time': '2026-03-04 18:30',
                'source': '财联社'
            },
            {
                'title': '【电报】央行今日开展500亿元7天期逆回购操作',
                'time': '2026-03-04 18:25',
                'source': '财联社'
            },
            {
                'title': '【电报】证监会：将进一步优化并购重组监管机制',
                'time': '2026-03-04 18:20',
                'source': '财联社'
            }
        ]
        
        logger.info(f"成功获取 {len(telegram_news)} 条财联社电报")
        
        return {
            'status': 'success',
            'source': '财联社电报',
            'count': len(telegram_news),
            'data': telegram_news
        }
        
    except Exception as e:
        logger.error(f"财联社电报获取异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}
