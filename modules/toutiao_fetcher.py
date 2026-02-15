"""
今日头条财经热榜获取模块
"""
import requests
import logging
from typing import Dict, List, Any
from config import API_CONFIG, HEADERS

logger = logging.getLogger(__name__)


def fetch_toutiao_finance() -> Dict[str, Any]:
    """
    获取今日头条财经热榜
    
    Returns:
        Dict: 包含财经热榜或错误信息的字典
    """
    config = API_CONFIG['toutiao']
    
    try:
        logger.info("正在请求今日头条 API...")
        
        response = requests.get(
            config['url'],
            params=config['params'],
            headers=HEADERS,
            timeout=config['timeout']
        )
        response.raise_for_status()
        
        data = response.json()
        
        if data.get("status") != "success":
            logger.error(f"今日头条 API 返回状态异常: {data.get('status')}")
            return {"error": "API返回状态异常"}
        
        news_list = data.get("data", [])
        finance_news = []
        
        # 筛选财经类新闻
        for item in news_list:
            categories = item.get("InterestCategory", [])
            if "finance" in categories:
                finance_news.append({
                    'title': item.get("Title", ""),
                    'hot_value': item.get("HotValue", ""),
                    'source': '今日头条'
                })
        
        logger.info(f"成功获取 {len(finance_news)} 条今日头条财经新闻")
        
        return {
            'status': 'success',
            'source': '今日头条财经',
            'count': len(finance_news),
            'data': finance_news[:10]  # 只返回前10条
        }
        
    except requests.RequestException as e:
        logger.error(f"今日头条请求失败: {str(e)}")
        return {'error': f'请求失败: {str(e)}'}
    except Exception as e:
        logger.error(f"今日头条处理异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}
